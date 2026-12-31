# monokōan

A dark and a light theme for [Zed](https://zed.dev), [Ghostty](https://ghostty.org), Herdr, [Orca](https://orca.dev) and the [terminal applications](#terminal-applications) below: the hues and arrangement of Monokai Pro, a little less saturated, on the plain greys of [kōan](https://koan.rocks), with kōan's mint for the green, the cursor and the accent.

![The same Rust file in the dark theme and in the light one](docs/monokoan.png)

## Zed

```sh
curl -fsSL --create-dirs -o ~/.config/zed/themes/monokoan.json \
  https://raw.githubusercontent.com/radiosilence/monokoan-themes/main/themes/monokoan.json
```

Restart Zed, open the theme selector (`cmd-k cmd-t`) and choose **monokōan dark** or **monokōan light**. To have it follow the system, set both in `settings.json`:

```json
"theme": { "mode": "system", "dark": "monokōan dark", "light": "monokōan light" }
```

The repository is also a Zed extension. Clone it and pass its directory to `zed: install dev extension` in the command palette.

## Ghostty

```sh
for t in monokōan "monokōan light"; do
  curl -fsSL --create-dirs -o ~/.config/ghostty/themes/"$t" \
    "https://raw.githubusercontent.com/radiosilence/monokoan-themes/main/ghostty/${t/ /%20}"
done
```

Then set `theme = monokōan` in Ghostty's config, or `theme = light:monokōan light,dark:monokōan` to follow the system, and reload it.

## Herdr

```sh
for t in monokōan "monokōan light"; do
  curl -fsSL --create-dirs -o ~/.config/herdr-app/themes/"$t".json \
    "https://raw.githubusercontent.com/radiosilence/monokoan-themes/main/herdr/${t/ /%20}.json"
done
herdr-app do app.theme --name monokōan
```

## Orca

```sh
orca plugin install radiosilence/monokoan-themes@main
```

Choose **monokōan** or **monokōan light** for the app in Settings → Appearance, and for the terminal in Settings → Terminal.

## Terminal applications

| Application                     | Copy                                     | To                                                                           | Then set                                                                                                                                     |
| ------------------------------- | ---------------------------------------- | ---------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Helix                           | `helix/*.toml`                           | `~/.config/helix/themes`                                                     | `theme = "monokōan"` in `config.toml`                                                                                                        |
| k9s                             | `k9s/*.yaml`                             | `~/.config/k9s/skins`, or `~/Library/Application Support/k9s/skins` on macOS | `skin: monokoan` under `k9s.ui` in `config.yaml`, or `K9S_SKIN=monokoan`                                                                     |
| btop                            | `btop/*.theme`                           | `~/.config/btop/themes`                                                      | `color_theme = "monokōan"` in `btop.conf`                                                                                                    |
| bat                             | `textmate/*.tmTheme`                     | `~/.config/bat/themes`                                                       | `--theme-dark=monokōan` and `--theme-light="monokōan light"` in `~/.config/bat/config`, then `bat cache --build`                               |
| delta                           | `delta/monokoan.gitconfig`               | anywhere                                                                     | `include.path` to it and `delta.features = monokoan` in Git's configuration. It takes the syntax theme from bat's cache, so set bat up first |
| broot                           | `broot/*.hjson` and `textmate/*.tmTheme` | `~/.config/broot/skins`                                                      | an entry in `imports` for each: `luma: [dark, unknown]` with `skins/monokoan.hjson`, and `luma: light` with `skins/monokoan-light.hjson`     |
| Codex                           | `textmate/*.tmTheme`                     | `~/.codex/themes`                                                            | `theme = "monokōan"` under `[tui]` in `config.toml`, or choose it from `/theme`                                                              |
| Claude Code                     | `claude-code/*.json`                     | `~/.claude/themes`                                                           | `"theme": "custom:monokoan"` in `settings.json`, or choose it from `/theme`                                                                  |
| glow, gh                        | `glamour/*.json`                         | anywhere                                                                     | `GLOW_STYLE` and `GLAMOUR_STYLE` to its path                                                                                                 |
| lsd                             | `lsd/monokoan.yaml`                      | `~/.config/lsd/colors.yaml`                                                  | `theme: custom` under `color` in `config.yaml`, and `LS_COLORS` for the names                                                                |
| `LS_COLORS`: lsd, fd, dust, zsh | `ls-colors/monokoan.sh`                  | anywhere                                                                     | source it from the shell's startup file                                                                                                      |
| fzf                             | `fzf/monokoan.opts`                      | anywhere                                                                     | `FZF_DEFAULT_OPTS_FILE` to its path                                                                                                          |
| zsh-patina                      | `zsh-patina/monokoan.toml`               | `~/.config/zsh-patina`                                                       | `theme = "file:~/.config/zsh-patina/monokoan.toml"` under `[highlighting]` in `config.toml`                                                  |
| lig                             | `lig/monokoan.toml`                      | the end of `~/.config/lig/config.toml`                                       | nothing: it is the `[colors]` table                                                                                                          |

The light themes are called `monokōan light` where the dark one is `monokōan`, and `monokoan-light` where it is `monokoan`. The macron is in the names that an application shows to people; every other name is plain. Helix's light theme needs `monokōan.toml` beside it.

bat and broot ask the terminal for its background and change with it. The others use the theme they are given.

Claude Code colours code with a syntax theme of its own, which a custom theme cannot change.

## Updating

Run the commands above again: they replace the files. For Orca, run `orca plugin update radiosilence.monokoan`, which follows `main` if the plugin was installed with `@main` and does nothing if it was installed without. Rebuild bat's cache, which delta reads too, with `bat cache --build`.

### Former names

Before 31 December 2026 the themes had other names in some applications. An installed copy keeps working until it is replaced. Then change the setting that chooses it, and delete the files under the former names:

| Application                    | Former name                       | Name                              |
| ------------------------------ | --------------------------------- | --------------------------------- |
| Zed                            | `monokoan dark`, `monokoan light` | `monokōan dark`, `monokōan light` |
| Ghostty                        | `Monokoan`, `Monokoan Light`      | `monokōan`, `monokōan light`      |
| Herdr, Helix, btop, bat, Codex | `monokoan`, `monokoan-light`      | `monokōan`, `monokōan light`      |

Replace broot's skins and delta's file together with the themes from `textmate`, whose names they contain. What is chosen by an identifier stays as it was: Orca, Claude Code, k9s, and delta's features.

## Colours

| | Dark | Light | In code |
|---|---|---|---|
| Ground | `#2a2a2a` | `#fafafa` |  |
| Text | `#e2e2e2` | `#2a2a2a` | variables, properties |
| Red | `#f9688a` | `#c82d61` | keywords, operators, tags |
| Orange | `#f79b6e` | `#c04108` | parameters |
| Yellow | `#fcd973` | `#a65700` | strings |
| Mint | `#7dd3a7` | `#1f7a50` | functions |
| Cyan | `#81dbe6` | `#007792` | types, attributes |
| Purple | `#ab9eed` | `#7058be` | numbers, constants |
| Grey | `#9e9e9e` | `#666666` | comments, punctuation |

Every one has at least 4.5:1 on its ground. Line numbers, and names that are disabled, hidden or ignored, are fainter.

The terminals follow Monokai Pro in giving orange the place of blue.

## Changing them

The theme files are generated from the [Pkl](https://pkl-lang.org) in `src`, and committed because the applications and the instructions above read them from here. `palette.pkl` names each colour by its role, and each module in `apps` renders one application's files.

```sh
mise install
mise run generate
```

The hues are Monokai Pro's, adjusted in OKLab by `colour.pkl`: the dark ones have a little less colour, and the light ones are as light as is still readable. Generating fails if text has less than 4.5:1 on its ground.

The name that people read is `name` in `palette.pkl`. To add an application, add a module to `src/apps` that lists its files in `output.files`. `hk check --all`, which CI runs, fails when a generated file does not match `src`, or a file spells the name another way.

## Licence

MIT. Not affiliated with Monokai Pro.
