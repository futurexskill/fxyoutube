# Apache NiFi version control with Git: commit, revert and change versions

Step-by-step sheet for the FutureX Skills hands-on lab video. Tested on Apache NiFi 2.13.0 with the GitHub flow registry
client in December 2026. Free to use.

## What and why
You save a **process group** as versions in a Git repository. When a change breaks your flow, you go back to the last
version that worked. NiFi connects to Git through a **registry client** that you set up once in Controller Settings.
NiFi 2.13.0 offers clients for GitHub, GitLab, Bitbucket, Azure DevOps and Gitea. This lab uses GitHub.

## Before you start
1. **A GitHub repository**, for example `nifi-flows` (private is fine), branch `main`, with **one folder** in it, for
   example `orders/` (add a file `orders/README.md` to create it). NiFi shows each top-level folder as a **bucket**.
   A repository with only a README at the top offers no bucket when you start version control.
2. **A fine-grained personal access token** on GitHub (Settings → Developer settings → Fine-grained tokens):
   - Repository access: **only** `nifi-flows`
   - Permissions: **Contents: Read and write** (Metadata: read is added automatically)
   - A short expiry, for example 7 days

   Never share the token or put it in a screenshot. NiFi stores it as a sensitive value and never shows it again.
3. **A process group to version.** Build "038 Orders Flow" (all stopped is fine):

   | Processor | Type | Settings |
   |---|---|---|
   | Generate Order | GenerateFlowFile | Run Schedule `1 min`; Custom Text: two lines of CSV, e.g. `order_id,amount` / `1,25.00` |
   | Tag Order | UpdateAttribute | add property `region` = `eu` |
   | Log Order | LogAttribute | auto-terminate `success` |

   Connect Generate Order → Tag Order (success) → Log Order (success).

## Part 1: Add the registry client
1. Global menu (☰) → **Controller Settings** → **Registry Clients** tab → **+**.
2. Type **GitHubFlowRegistryClient** → Add. Name: `github-flows`.
3. Edit → Properties:

   | Property | Value |
   |---|---|
   | GitHub API URL | `https://api.github.com/` (default) |
   | Repository Owner | your GitHub user or organization |
   | Repository Name | `nifi-flows` |
   | Default Branch | `main` (default) |
   | Authentication Type | `PERSONAL_ACCESS_TOKEN` (default is NONE) |
   | Personal Access Token | paste your token (sensitive) |
   | Parameter Context Values | `RETAIN` (default). `REMOVE` leaves parameter values out of the commit |

4. Apply. Then ⋮ → **Verify**: green checks for validation, authentication, read access, "Found 1 visible bucket" and
   write access.

## Part 2: Start version control
1. Right-click the group → **Version** → **Start version control**.
2. Registry `github-flows`, Bucket `orders`, Flow name `orders-flow`, Comment `first working version` → Save.
3. A green check (**Up to date**) appears next to the group name. On GitHub, `orders/` now holds the flow as a JSON file.

## Part 3: Change, look, commit
1. Inside the group, open Tag Order and add `channel` = `web`. Move a processor.
2. Back on the parent canvas the icon shows **Locally modified**. Right-click → Version → **Show local changes** lists
   every difference (property added, position changed).
3. Version → **Commit local changes**, comment `add channel attribute`. That is version 2; the icon is green again.

## Part 4: Revert
1. Change Generate Order's Run Schedule from `1 min` to `10 sec`. The icon shows Locally modified.
2. Version → **Revert local changes** → confirm (close the progress dialog). Run Schedule is `1 min` again.

## Part 5: Change version
1. Version → **Change version** → pick version 1. The `channel` attribute is gone, and the icon shows **Stale** (a newer
   version exists).
2. Change version back to version 2 → **Up to date**.

## Part 6: Import into a new group
1. Drag **Import from Registry** (the cloud icon in the toolbar, next to Process Group) onto the canvas.
2. Pick `github-flows` → `main` → `orders` → `orders-flow` → latest version → Import.
3. You now have a second group with the same flow and version. This is how a production NiFi loads exactly the version
   you tested.

## Status icons
| Icon | Meaning |
|---|---|
| Up to date | everything is saved and this is the newest version |
| Locally modified | you changed something that is not committed yet |
| Stale | a newer version exists in the repository |
| Sync failure | NiFi cannot reach the repository: check the client and the token |

## Good to know
- You version a **process group**, never the whole canvas. Put flows into groups first.
- **Sensitive** parameter values (passwords) are never written to Git; other parameter values are (unless REMOVE).

## Try it yourself
1. Inside the group, set Log Order's Log Level to `warn`. Commit it as version 3 with the comment `log level warn`.
2. Open `nifi-flows` on GitHub and look at the commits: every version you saved is there, with your comment.
3. Use Change version to go back to `add channel attribute`. Check that Log Level is `info` again.

## Clean up
Delete the token on GitHub when you are done (or let it expire). Stop version control on the groups if you no longer
need it.

More: https://futurexskills.com
