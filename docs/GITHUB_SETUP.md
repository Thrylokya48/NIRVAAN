# Connecting the GitHub repository

Repository: **`Thrylokya48/NIRVAAN`** · default branch **`main`** · public

This workspace authenticates to GitHub with a **fine-grained personal access token** that is
restricted to this one repository. There is no OAuth app, no GitHub App installation, and no
managed/Composio GitHub integration involved.

## Already done

```
git init -b main
git remote add origin https://github.com/Thrylokya48/NIRVAAN.git
git fetch origin main
git checkout -B main origin/main          # branch main tracks origin/main
git config credential.helper '!f() { test "$1" = get && printf "username=x-access-token\npassword=%s\n" "$GITHUB_TOKEN"; }; f'
```

The credential helper is a one-line shell snippet stored in `.git/config`. It holds **no
secret** — it reads `$GITHUB_TOKEN` from the environment at the moment git asks for
credentials. That means the token never appears in `.git/config`, in the remote URL, in
`git remote -v`, or in any shell history file.

## 1. Create the fine-grained token

1. GitHub → your avatar → **Settings** → **Developer settings**
   → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
2. **Token name:** `nirvaan-workspace`
3. **Expiration:** 90 days (renew when it lapses; rotate immediately if it ever leaks).
4. **Resource owner:** `Thrylokya48`
5. **Repository access:** *Only select repositories* → **NIRVAAN**
6. **Repository permissions** — grant only these:

   | Permission | Level | Why |
   | --- | --- | --- |
   | **Contents** | Read and write | clone, fetch, commit, push |
   | **Metadata** | Read-only | mandatory, auto-selected |
   | **Workflows** | Read and write | only needed to push `.github/workflows/` changes — the repo now has `ci.yml`, so include it |
   | **Pull requests** | Read and write | optional, only if you work through PRs |

   Leave every other permission at **No access**. Nothing under *Account permissions* is
   needed.
7. **Generate token** → copy the `github_pat_…` value (shown once).

## 2. Put it in the workspace

Add it to the project's `.env` (git-ignored):

```
GITHUB_TOKEN=github_pat_xxx
```

Either paste it to me and I will write it into `.env`, or create the file yourself:

```bash
cp .env.example .env      # if .env does not exist yet
printf 'GITHUB_TOKEN=%s\n' 'github_pat_xxx' >> .env
```

`GITHUB_TOKEN` is auto-loaded into the shell for this project, which is exactly what the
credential helper reads. To confirm it is picked up (never prints the value):

```bash
[ -n "$GITHUB_TOKEN" ] && echo "token present" || echo "token missing"
git ls-remote --heads origin        # authenticated read; no prompt
```

If you prefer to bypass `.env` for a single session: `export GITHUB_TOKEN=github_pat_xxx`.

## 3. Commit and push

```bash
git add -A
git commit -m "chore: configure NIRVAAN python workspace"
git push -u origin main
```

Git will use `x-access-token` as the username and the PAT as the password — that is the
documented way to use a fine-grained token over HTTPS.

## Verifying the token is scoped correctly

```bash
curl -s -H "Authorization: Bearer $GITHUB_TOKEN" https://api.github.com/user/repos \
  | python3 -c "import json,sys; print([r['full_name'] for r in json.load(sys.stdin)])"
```

Only `Thrylokya48/NIRVAAN` should appear. If other repositories show up, the token is wider
than intended — revoke it and regenerate with *Only select repositories*.

## Rotating or revoking

- Rotate: generate a new token, update `GITHUB_TOKEN` in `.env`, push once to confirm.
- Revoke: GitHub → Settings → Developer settings → Fine-grained tokens → **Revoke**.
  Pushes then fail with `403`; nothing else in the workspace breaks.

## Notes

- `.env` is git-ignored, so the token cannot be committed by accident. Never paste it into a
  tracked file, a notebook output, or a commit message.
- If you ever see a token inside a remote URL (`https://…@github.com/…`), that is a mistake —
  reset it with
  `git remote set-url origin https://github.com/Thrylokya48/NIRVAAN.git`.
- CI in `.github/workflows/ci.yml` uses the built-in `GITHUB_TOKEN` that Actions provides;
  your personal token is not used there and does not need to be added as a secret.
