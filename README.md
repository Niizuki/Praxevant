# Praxevant

<img src="identity/confluence.svg" alt="" width="96" height="96">

**Principles into practice.**

Working rules that your AI coding agent installs in your project, and that every later session follows.

AI agents write code quickly, but each new session starts from nothing. It doesn't know what you decided last week, how far it may go without asking, or what "done" means here. So tests get skipped, small requests grow into large changes, and "all finished" sometimes isn't.

Praxevant writes those answers into the project itself, as plain Markdown the agent reads before it works:

- **Stay within the task.** Do what was asked, and bring real decisions to you.
- **Test first, report truthfully.** Say what ran, what failed and what wasn't checked.
- **Protect what exists.** Look for real data and users before replacing anything, and keep Git history safe.
- **Ask before anything paid,** and keep secrets out of code and logs.
- **Write in plain words.** You shouldn't need to be an engineer to follow a report or make a decision.

Think of it as **a skill that lives in your repository**. A skill usually sits with the agent, which loads it when a task calls for it. Praxevant is written into the project itself:

- **Always on.** It applies from the start of every session, and nobody has to call it.
- **Fitted to your project.** It holds your own settings and keeps the rules you already had.
- **Kept with your code.** Everyone who clones the project gets the same rules, and a change to them shows in Git like any other.

Like a skill, it keeps the details in separate guides, which the agent opens only when its task needs them.

## Try it

In your project's folder, get a copy of Praxevant beside it:

```bash
git clone https://github.com/Niizuki/Praxevant.git ../praxevant
```

Then tell your agent:

```text
Adopt Praxevant in this project. I've cloned it to ../praxevant.
```

The agent studies your project, usually asks you a single question up front, and does the rest itself. Allow 20 to 30 minutes. For a small project, or a first look, ask for the lighter version:

```text
Do a light adoption of Praxevant in this project. I've cloned it to ../praxevant.
```

## What you get

- **A main rules file,** `AGENTS.md`, with the rules and your settings. Your existing rules are kept. Where one conflicts with Praxevant, the agent shows you both and recommends one, and yours stands until you decide.
- **Short task guides** for testing, Git, planning, screens, documentation and more. The agent opens only the ones its task needs.
- **A list of what it found.** On the fictional booking app used to test Praxevant, that included a payment key in the code, an unprotected way to wipe the database, and card numbers in the logs.
- **Settings you change with one sentence,** such as whether the agent may merge its own work, or keep going while you're away.

Adopting changes none of your code. Bringing the code in line with the rules is separate work, and you decide what to do and when. Everything lives in your repository as plain text files, with no service to sign up for and nothing that has to keep running, so you can read it, edit it or delete it.

## What's inside

Praxevant has eight parts, called pillars. Take them all, or only the ones you want.

### Agent OS

How agents work, in any repository.

| Pillar | What it covers |
| --- | --- |
| [Concord](modules/concord/README.md) | Working with you, Git, delegation and reviews |
| [Compass](modules/compass/README.md) | Planning larger work in stages, and audits |
| [Invariant](modules/invariant/README.md) | Rules that stay clear, true and read |

### Software engineering

What agents build.

| Pillar | What it covers |
| --- | --- |
| [Anvil](modules/anvil/README.md) | Tests and evidence that something works |
| [Prism](modules/prism/README.md) | User interfaces from shared, typed parts |
| [Keystone](modules/keystone/README.md) | Clear boundaries between parts of the code |
| [Folio](modules/folio/README.md) | Documentation that stays findable and correct |
| [Foundation](modules/foundation/README.md) | Security, settings, data and technology |

## Where it stands

This is version **0.2.4**. Praxevant is in regular use in nine of its maintainer's projects, among them a simulation game, a database specification and an analysis tool with a web interface, and what happens there shapes each release. Rules may still change before 1.0, and your agent can [update an installed copy](adoption/README.md#updating-an-existing-adoption) while keeping everything that is yours.

Tried it? [Tell us what helped and what got in the way](CONTRIBUTING.md).

## Go deeper

- **Using it:** [adoption guide](adoption/README.md), [settings](adoption/owner-settings.md), [changelog](CHANGELOG.md)
- **How it is defined:** [specification](specification.md), [decisions](docs/decisions/README.md), [audits](docs/audits/README.md)
- **The project itself:** [its own adoption](docs/adoption.md), [source provenance](docs/upstream.md), [releasing](docs/releasing.md), [visual identity](identity/README.md)

## Licence

All of Praxevant, every pillar included, is offered under [CC0 1.0 Universal](LICENSE-CC0) or the [MIT License](LICENSE-MIT), at your choice. Attribution is never required under CC0, but it is appreciated: a link to [Praxevant](https://github.com/Niizuki/Praxevant) where you use it, or a line such as "Built with Praxevant". Releases up to 0.2.1 were offered under CC0 1.0 alone. The fixture projects under `trials/fixtures` are fictional, and their licence files are part of the fiction.
