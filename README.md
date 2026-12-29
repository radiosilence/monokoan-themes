# Monokoan

A dark and a light theme for [Zed](https://zed.dev), [Ghostty](https://ghostty.org), Herdr, [Orca](https://orca.dev) and the [terminal applications](#terminal-applications) below: the hues and arrangement of Monokai Pro, a little less saturated, on the plain greys of [kōan](https://koan.rocks), with kōan's mint for the green, the cursor and the accent.

![The same Rust file in the dark theme and in the light one](docs/monokoan.png)

## Zed

```sh
curl -fsSL --create-dirs -o ~/.config/zed/themes/monokoan.json \
  https://raw.githubusercontent.com/radiosilence/monokoan-themes/main/themes/monokoan.json
```

Restart Zed, open the theme selector (`cmd-k cmd-t`) and choose **monokoan dark** or **monokoan light**. To have it follow the system, set both in `settings.json`:

```json
"theme": { "mode": "system", "dark": "monokoan dark", "light": "monokoan light" }
```

The repository is also a Zed extension. Clone it and pass its directory to `zed: install dev extension` in the command palette.

## Ghostty

```sh
for t in Monokoan "Monokoan Light"; do
  curl -fsSL --create-dirs -o ~/.config/ghostty/themes/"$t" \
    "https://raw.githubusercontent.com/radiosilence/monokoan-themes/main/ghostty/${t/ /%20}"
done
```

Then set `theme = Monokoan` in Ghostty's config, or `theme = light:Monokoan Light,dark:Monokoan` to follow the system, and reload it.

## Herdr

```sh
for t in monokoan monokoan-light; do
  curl -fsSL --create-dirs -o ~/.config/herdr-app/themes/$t.json \
    https://raw.githubusercontent.com/radiosilence/monokoan-themes/main/herdr/$t.json
done
herdr-app do app.theme --name monokoan
```

## Orca

```sh
orca plugin install radiosilence/monokoan-themes
```

Choose **Monokoan** or **Monokoan Light** for the app in Settings → Appearance, and for the terminal in Settings → Terminal.

## Terminal applications

| Application | Copy           | To                                                                           | Then set                                                                 |
| ----------- | -------------- | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Helix       | `helix/*.toml` | `~/.config/helix/themes`                                                     | `theme = "monokoan"` in `config.toml`                                    |
| k9s         | `k9s/*.yaml`   | `~/.config/k9s/skins`, or `~/Library/Application Support/k9s/skins` on macOS | `skin: monokoan` under `k9s.ui` in `config.yaml`, or `K9S_SKIN=monokoan` |
| btop        | `btop/*.theme` | `~/.config/btop/themes`                                                      | `color_theme = "monokoan"` in `btop.conf`                                |

The light themes are called `monokoan-light`. Helix's needs `monokoan.toml` beside it.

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

To add an application, add a module to `src/apps` that lists its files in `output.files`. `hk check --all`, which CI runs, fails when a generated file does not match `src`.

## Licence

MIT. Not affiliated with Monokai Pro.
