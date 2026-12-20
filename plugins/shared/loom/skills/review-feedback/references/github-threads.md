# Inventory GitHub Review Feedback

Resolve the requested repository and PR first. Prefer the supplied PR URL. Use the current branch only when the request refers to it. Start with an index instead of loading every discussion into context.

~~~bash
gh pr view PR -R OWNER/REPO --json headRefOid,reviews,comments --jq '{headRefOid,reviews:[.reviews[]|{state,submittedAt}],comments:[.comments[].url]}'
~~~

General comments and review summaries are not an inventory of inline threads. With the target values substituted, page through the latter separately:

~~~bash
gh api graphql --paginate -F owner=OWNER -F repo=REPO -F pr=PR -f query='
query($owner:String!, $repo:String!, $pr:Int!, $endCursor:String) {
  repository(owner:$owner, name:$repo) {
    pullRequest(number:$pr) {
      headRefOid
      reviewThreads(first:50, after:$endCursor) {
        pageInfo { hasNextPage endCursor }
        nodes { id isResolved isOutdated path comments(first:1) { nodes { url } } }
      }
    }
  }
}'
~~~

Use a numeric PR value. A GraphQL error, missing repository, or interrupted page is incomplete coverage, not an empty result. Recheck the head if it changes between pages.

Read the full discussion for relevant threads before acting, including follow-up replies. The first comment URL is only a locator. If the user asks for a complete audit, also verify pagination of general comments, reviews, and replies. Never equate zero inline threads with approval.

Group duplicates by the behavior at issue, keeping links to each original thread. An outdated anchor can still describe a live bug; a resolved thread does not normally need reopening. Distinguish already addressed, actionable, disputed, and blocked items. For a partial request, work only on the selected items. A local decision does not update GitHub.
