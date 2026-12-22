#!/usr/bin/env python3
import argparse
import base64
import json
import os
import re
import shutil
import struct
import sys
import tempfile
import time
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

API = "https://api.meshy.ai/openapi/v2"
USER_AGENT = "loom/0.3.0"
IMAGE_TYPES = {".jpg": "jpeg", ".jpeg": "jpeg", ".png": "png", ".webp": "webp"}
MAX_IMAGE_BYTES = 20_000_000
POLL_TIMEOUT = 600


class MeshyError(RuntimeError):
    pass


def api_request(key, route, payload=None):
    request = Request(
        f"{API}/{route}",
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
    )
    request.add_unredirected_header("Authorization", f"Bearer {key}")
    try:
        with urlopen(request, timeout=30) as response:
            task = json.load(response)
            retry_after = response.headers.get("Retry-After", "")
    except HTTPError as exc:
        hint = {
            400: "Check the input and model options.",
            401: "Check MESHY_API_KEY.",
            402: "Check the Meshy credit balance and plan.",
            429: "The Meshy rate or concurrency limit was reached.",
        }.get(exc.code, "")
        raise MeshyError(f"Meshy API HTTP {exc.code}. {hint}".rstrip()) from None
    except (URLError, HTTPException, TimeoutError, ValueError):
        raise MeshyError("Could not read the Meshy API response.") from None
    if not isinstance(task, dict):
        raise MeshyError("Expected a Meshy task object.")
    return task, int(retry_after) if retry_after.isascii() and retry_after.isdecimal() else 5


def image_data_uri(path):
    image_type = IMAGE_TYPES.get(path.suffix.lower())
    if not image_type:
        raise MeshyError("Use a local JPG, PNG, or WebP image.")
    with path.open("rb") as source:
        data = source.read(MAX_IMAGE_BYTES + 1)
    if not 0 < len(data) <= MAX_IMAGE_BYTES:
        raise MeshyError("The image must be non-empty and at most 20 MB.")
    return f"data:image/{image_type};base64,{base64.b64encode(data).decode('ascii')}"


def task_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9_-]{1,100}", value):
        raise MeshyError("Expected a valid Meshy task ID.")
    return value


def wait_for_glb(key, accepted_id, task, delay):
    deadline = time.monotonic() + POLL_TIMEOUT
    while task.get("status") in ("PENDING", "IN_PROGRESS"):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise MeshyError("Timed out waiting for Meshy.")
        time.sleep(min(max(delay, 1), remaining))
        if time.monotonic() >= deadline:
            raise MeshyError("Timed out waiting for Meshy.")
        task, delay = api_request(key, f"tasks/{accepted_id}")
    status = task.get("status")
    if status in ("FAILED", "CANCELED"):
        raise MeshyError(f"Meshy task {status}. Check the task in your Meshy account for details.")
    if status != "SUCCEEDED":
        raise MeshyError("Meshy returned an unexpected task status.")
    credits = task.get("consumed_credits")
    print(f"Meshy task SUCCEEDED; credits: {credits if type(credits) is int else 'unknown'}", flush=True)
    try:
        url = task["output"]["model_urls"]["glb"]
        parsed = urlsplit(url)
        if not isinstance(url, str) or parsed.scheme != "https" or not parsed.hostname:
            raise ValueError
    except (KeyError, TypeError, ValueError):
        raise MeshyError("Meshy did not return a valid HTTPS GLB URL.") from None
    return url


def download_glb(url, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        request = Request(url, headers={"User-Agent": USER_AGENT})
        with urlopen(request, timeout=30) as source:
            header = source.read(12)
            if len(header) != 12:
                raise MeshyError("The download is not a GLB file.")
            magic, version, size = struct.unpack("<4sII", header)
            if magic != b"glTF" or version != 2 or size < 20:
                raise MeshyError("The download is not a GLB 2.0 file.")
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as output:
                temporary = Path(output.name)
                output.write(header)
                shutil.copyfileobj(source, output)
                if output.tell() != size:
                    raise MeshyError("The GLB download is incomplete or corrupt.")
        temporary.replace(path)
    except HTTPError as exc:
        raise MeshyError(f"GLB download failed (HTTP {exc.code}).") from None
    except (URLError, HTTPException, TimeoutError):
        raise MeshyError("Could not download the GLB.") from None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate and download a static Meshy GLB.")
    commands = parser.add_subparsers(dest="command", required=True)
    text = commands.add_parser("text", help="Generate from a prompt.")
    text.add_argument("--prompt", required=True)
    image = commands.add_parser("image", help="Generate from a local image.")
    image.add_argument("--image", required=True, type=Path)
    download = commands.add_parser("download", help="Wait for and download an existing task without submitting a new one.")
    download.add_argument("task_id")
    for command in (text, image, download):
        command.add_argument("--out", required=True, type=Path, help="Output .glb path.")
    for command in (text, image):
        command.add_argument("--model", default="latest", choices=("latest", "meshy-smart-topology-latest"))
        command.add_argument("--texture-model", default="meshy-7", choices=("meshy-7", "meshy-n1", "meshy-6-lite"))
        command.add_argument("--mesh-only", action="store_true", help="Skip texturing to reduce credit cost.")
    args = parser.parse_args(argv)

    key = os.environ.get("MESHY_API_KEY", "").strip()
    if not key:
        parser.error("Set MESHY_API_KEY in the environment.")
    if args.out.suffix.lower() != ".glb":
        parser.error("--out must end in .glb.")

    accepted_id = None
    try:
        if args.command == "download":
            accepted_id = task_id(args.task_id)
            task, delay = api_request(key, f"tasks/{accepted_id}")
        else:
            payload = {"ai_model": args.model, "should_texture": not args.mesh_only, "target_formats": ["glb"]}
            if not args.mesh_only:
                payload["texture_model"] = args.texture_model
            if args.command == "text":
                prompt = args.prompt.strip()
                if not 1 <= len(prompt) <= 800:
                    raise MeshyError("Use a prompt of 1 to 800 characters.")
                payload["prompt"] = prompt
            else:
                payload["image_url"] = image_data_uri(args.image)
            try:
                task, delay = api_request(key, f"{args.command}-to-3d", payload)
                accepted_id = task_id(task.get("id"))
            except MeshyError as exc:
                raise MeshyError(f"{exc} Check Meshy task history before submitting again.") from None

        print(f"Meshy task ID: {accepted_id}", flush=True)
        url = wait_for_glb(key, accepted_id, task, delay)
        download_glb(url, args.out)
        print(f"Downloaded {args.out}")
    except (MeshyError, OSError, KeyboardInterrupt) as exc:
        print(f"Error: {exc if not isinstance(exc, KeyboardInterrupt) else 'Interrupted.'}", file=sys.stderr)
        if accepted_id:
            print("Reuse the task ID with the download command instead of submitting again.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
