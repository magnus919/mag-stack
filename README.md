# mag-stack

`mag-stack` is a project made by and for @magnus919 for my own day-to-day work as a technology leader. Inspired conceptually by [pstack](https://github.com/backnotprop/pstack), I wanted some agent configuration that was unique to how I work that I could take with me from job to job.

But I also wanted to lead by example, and open source this. Not for the purpose of accepting feature requests or pull requests, but to encourage folks to fork it and change it to work for themselves.

A lot of this isn't going to encapsulate end-to-end methodologies like traditional [agent skills](https://github.com/magnus919/agent-skills), but rather encapsulate a lot of how I try to mindfully lead so that when my agents are assisting me they are already aligned to how I think and act without needing further elaboration.

While most of my other repositories are made with, by, and for AI agents, `mag-stack` is hand-curated by a single human. It's going to be slow going, always incomplete, often messy and insufficient. It turns out AI's learned how to slop from humans, and I'm no exception. Take this body of work more for inspirational value than for completeness. Besides, this is very overfitted for me and should not be considered ready for consumption by anyone else.

The `/magnus` skill is the entry point to this collection and will route among other skills as-needed.

## Install Mag-Stack

The marketplace and plugin are both named `mag-stack`. The plugin contains
[magnus](plugins/mag-stack/skills/magnus/SKILL.md) and its five
references. If you linked the old `magnus/` directory, update that link to
`plugins/mag-stack/skills/magnus/` or disable the standalone copy before
installing the plugin.

From the root of a checkout containing these catalogs, use one of the following.

### Codex and ChatGPT desktop

```sh
codex plugin marketplace add "$PWD"
codex plugin add mag-stack@mag-stack
```

Restart the desktop app and check its plugin directory in Codex.
[OpenAI's plugin guide](https://developers.openai.com/plugins/build/plugins)
describes local discovery and workspace administration.

### Claude Code

```sh
claude plugin marketplace add "$PWD"
claude plugin install mag-stack@mag-stack
```

Start a fresh session and check the slash menu for `/mag-stack:magnus`.
[Claude Code namespaces plugin skills](https://code.claude.com/docs/en/plugins/install).

### Hermes Agent

**Full collection.** Clone once, or use an existing checkout.

```sh
git clone https://github.com/magnus919/mag-stack.git ~/mag-stack
```

Append the checkout's skills directory to `skills.external_dirs` in your
active Hermes profile's `config.yaml` (normally `~/.hermes/config.yaml`).
Keep any existing entries and adjust the path if you cloned elsewhere.

```yaml
skills:
  external_dirs:
    - ~/mag-stack/plugins/mag-stack/skills
```

Start a new Hermes session. Hermes reads the collection directly from disk.
Review updates, run `git -C ~/mag-stack pull --ff-only` and start a fresh
session to pick up new skills. Remove the directory entry to disconnect
the collection. A separately installed skill with the same name can take
precedence over the checkout.

**Single skill.** Install only `magnus` directly from GitHub through Hermes Skills Hub. No local
checkout or plugin marketplace registration is required.

```sh
hermes skills install magnus919/mag-stack/plugins/mag-stack/skills/magnus
```

Review the community skill prompt before confirming. Hermes installs
`magnus` with all five references. To remove it, run
`hermes skills uninstall magnus`.

### GitHub and personal uploads

For Codex and Claude Code, replace `"$PWD"` in the
marketplace command with `magnus919/mag-stack`. Fork users should substitute
their own repository. Keep the second command unchanged.

For a personal skill, use the release's `magnus.zip` when available.
The GitHub source archive includes the entire repository. Follow the
[ChatGPT upload instructions](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
or [Claude upload instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
if your account allows uploads. Personal uploads are separate from plugin installs.

### Remove

Run the pair for the client you used.

```sh
codex plugin remove mag-stack@mag-stack
codex plugin marketplace remove mag-stack

claude plugin uninstall mag-stack@mag-stack
claude plugin marketplace remove mag-stack
```

See [release checks and rollback](RELEASING.md) for maintainer instructions.
