# checkmate guide

[Back to the overview](../README.md) | [Latest release](https://github.com/KiplingFFXI/checkmate/releases/latest) | [Release changes](../CHANGELOG.md)

- [Install or update](#install-or-update)
- [Set up your display](#set-up-your-display)
- [Use presets, previews and undo](#use-presets-previews-and-undo)
- [Choose what to show](#choose-what-to-show)
- [Understand estimates and refresh readings](#understand-estimates-and-refresh-readings)
- [Filter Dangers and read move details](#filter-dangers-and-read-move-details)
- [Find and track BLU spells](#find-and-track-blu-spells)
- [Read Effects and pet estimates](#read-effects-and-pet-estimates)
- [Use commands](#use-commands)
- [What checkmate reads, sends and saves](#what-checkmate-reads-sends-and-saves)
- [Source and license](#source-and-license)

checkmate is an Ashita v4 addon for Phoenix. It adds monster details and combat estimates to your `/check`, with an optional target overlay. Choose what shows, put each part where you want it, and change its words, colors and abbreviations.

Phoenix staff approved checkmate for use on Phoenix.

## Install or update

1. Download `checkmate-<version>.zip` from the [latest release](https://github.com/KiplingFFXI/checkmate/releases/latest).
2. Extract it into your Phoenix `addons` folder. The result should be `addons\checkmate\checkmate.lua`.
3. Type `/addon load checkmate` in game.
4. To load it automatically, enable checkmate under **Manually installed** in the Phoenix launcher's Addons page. Or add `/addon load checkmate` to `scripts\default.txt`, outside the launcher's managed block. Use one method.

For an update, replace the old `addons\checkmate` folder with the new one, then type `/addon reload checkmate` if the addon is already loaded. Otherwise use `/addon load checkmate`. Settings and profiles are kept separately in `config\addons\checkmate\`; leave that folder in place.

## Set up your display

Type `/checkmate` to open settings. **Find settings** searches controls and their help. **Previous match** and **Next match** step through results on the current tab. The tabs and search stay at the top while the page scrolls. Resize the panel to fit your screen; controls wrap as the width changes.

Escape closes settings while the panel has focus, including during combat. A text field, dropdown or reset confirmation gets the first press; press Escape again to close the panel. Cancelling a reset leaves your settings as they are. You can also close settings with the X or `/checkmate`.

- **Display** has **Rows**, **Chat format** and **Overlay options** views. Rows puts chat and overlay choices in one table, with shared labels, order and line breaks. Use **Enabled only** to shorten the list. At smaller widths, **+** opens a row's layout controls and **-** closes them. They stay open while you search; clearing **Find settings** restores your previous selection. **Options** goes straight to that row's controls. **Back to Display** returns to the rows.
- **Combat** groups combat settings into compact Offense and Defense tables. Grade cutoffs are under Advanced.
- **Merits** keeps supported merit ranks in collapsible categories. **Use my merits when I zone** is at the top; turn it off to keep your manual choices. **From game** shows the last rank received from the server. Rows say whether the selected rank changes estimates or is for reference only. **Manual** marks a rank that differs from the game. **Restore game ranks** replaces choices with known ranks, leaves unread choices alone, and supports Undo.
- **Appearance** holds skins, colors and fonts. Overlay appearance sits below Window style. Detailed color groups start folded, and **Tabs** is folded at the bottom. Hiding a tab does not turn off its features, and Appearance always stays available.
- **Abbreviations** lets you shorten the addon's words separately in chat and the overlay.
- **Profiles** offers starter presets and saves a setup for reuse across characters or a main job. Profile changes leave your window position and hidden tabs alone.

Hover a control's help marker for its explanation. In the overlay, hover text or icons for a short result, inputs and conditions. **Target details**, available at the top of every tab or through **Open target details** on Monster, keeps supported combat and monster notes and full Links, Dangers, Drops and Steal lists for enabled rows, including your last manual `/check` when the overlay is off. The full drop list keeps items hidden by your item limit or minimum chance. It uses the TH value captured for that reading. Its search, filters and folded sections do not remove anything from **Copy details**. Relative ages update while the view is open and when you copy it.

Under **Display > Rows > Job settings**, **Hide BLU learning unless my main job is BLU** hides learning information on other main jobs. BLU spell landing estimates and the spell finder stay available. **Hide Steal when I can't use it** checks your main and support jobs and the level needed for Steal. Both start off, apply to chat and the overlay, and leave your row selections saved. Hidden rows return when your jobs qualify. Display explains when a job rule is hiding a selected row.

**Treasure Hunter** offers **Manual** or **Automatic** in Job settings and Drops. Manual is the default and shows the TH slider, including for party estimates. Automatic shows the TH value being used and hides the manual slider. Your manual value stays saved and returns when you select Manual.

Automatic uses your current client traits and supported equipped gear, with Phoenix's TH cap. It follows job, effective-level and gear changes, but does not read TH already applied to the monster or another player's TH. If an automatic reading is unavailable, the display says it is using your saved manual value. `/checkmate th <0-4>` selects Manual and sets it. Display reset restores the job rules and TH mode without clearing your manual TH level.

For a shorter panel, enable **Appearance > Window style > Compact tab navigation**, or use `/checkmate compacttabs on`. It replaces the wrapped tab buttons with one selector. Search and hidden tabs still work. Settings categories remember your open and closed choices for this character between reloads. Search opens them temporarily without replacing those choices.

Choose **Mint** for dark green panels and mint highlights, or **Lavender** for dark plum panels and soft purple highlights. Both are under **Appearance > Window style > Skin**. You can also use `/checkmate skin mint` or `/checkmate skin lavender`.

## Use presets, previews and undo

Open **Profiles** and choose a preset. The list explains its changes before you apply it. **Preview preset** shows it with sample data; **Apply preset** makes it your current layout.

| Preset | Focus |
|---|---|
| Minimal | Difficulty, aggro and links. |
| Melee | Hit rate, pDIF, crits, weaknesses and effects. |
| Mage | Elemental and Enfeebling estimates, weaknesses and effects. |
| Ranged | Ranged hit rate and pDIF, weaknesses and distance. |
| Tank | Evade, shield block, parry, incoming crits and dangers. |
| Blue Mage | Unlearned spells, learning requirements and monster information. |
| Pet Job | Pet estimates, weaknesses, Charm eligibility and aggro. |
| Thief | Rewards, drops and Steal, with their conditions. |

Presets enable the overlay, change the selected rows and their order, and limit long lists to three entries. Full Links, Dangers and reward lists remain in Target details. To see more drops directly in chat or the overlay, raise Most items shown under Drops. Presets keep your colors, fonts, labels, abbreviations, window positions, hidden tabs, merits, Treasure Hunter and manual accuracy inputs. A preset does not add an estimate that the selected monster or your current inputs cannot support.

Saved profiles are shared across characters in the same installation. **Save as new** keeps existing names protected; select a saved profile and use **Overwrite** to replace it. If a profile save is busy, try again in a moment. A busy or failed save leaves your saved profiles in place.

### Preview and undo

**Preview** at the top of settings shows either Chat or Overlay, using Sample or Current target data. It reads the result already available and sends no requests. The preview uses text for game symbols; **Print a sample** shows the real chat output.

**Undo last change** restores recent settings changes during this session, including loading a profile or applying a preset. Under **Reset...**, **Reset this tab** restores the current tab while keeping manual combat inputs, custom labels and window positions. Appearance resets styling, Abbreviations resets custom words, and Profiles clears job links without deleting saved profiles. **Undo overwrite** restores the previous saved version of a profile if it has not changed again. The heading tells you when your settings are modified from a preset or saved profile.

On Merits, the menu says **Reset autofill option** because it only turns zone autofill back on. Your selected ranks stay in place. Use **Restore game ranks** to replace the ranks that have been read.

**Reset... > Reset all settings** restores every setting for the current character after confirmation, including manual inputs, merits, labels, colors, layout, positions and job links. You must be logged into a character. Saved profiles and other characters' settings stay as they are. It also clears remembered readings and Undo history. Use **Cancel** to keep your settings.

**Clear all rows** under **Display > Rows** turns off every chat and overlay row, including rows hidden by a filter. It keeps your labels, layout, appearance and other settings. The game's own `/check` line stays visible when every chat row is off. **Undo last change** restores the selection. You can also use `/checkmate clearall` and `/checkmate undo`.

## Choose what to show

| Part | What it tells you |
|---|---|
| Name and level | The monster's name, exact observed level or source level range, difficulty, and optional ID or NM placeholder note. |
| Combat numbers | Your hit rate, evade rate, crit rate, crit taken, off-hand and ranged estimates. Magic uses a selected spell for each school. |
| pDIF | Your normal attack multiplier range, Attack/Defense ratio, or both. Main-hand, off-hand and ranged each have their own row. |
| Shield block and Parry | Separate chances for eligible normal attacks, using your jobs, current skills and equipped gear. |
| Aggro and Links | Detection methods, source conditions and monsters that can link. Full link lists remain in Target details. |
| Weaknesses | One row for elements, weapon damage types, immunities and Charm. Select its components separately for chat and overlay. |
| Effects | Buffs and debuffs reported to your client or estimated from supported actions, with time left where a duration is supported. |
| Monster facts | Separate rows for Family, HP and MP, Movement, Pursuit, Spawn, Claim shield, Dangers, Blue Magic, Fight rules, Traits, Crystal and Rewards. |
| Drops and Steal | Source drop chances, Treasure Hunter options, possible Steal items and a conditional Steal chance where supported. |
| Pet | Your pet's level range, hit rate and evade rate when enough information is available. |

**Weaknesses** brings the related controls together. **Blue Magic** and **Pets** have their own tabs, **Pursuit** is on Aggro, and Effects stays on its own tab. Display controls which rows appear, their order and their line breaks. Name and level stays first; the evasion and defense reading follows difficulty.

**Links** groups matching names by family, such as **Goblin family (Sight)**. Two or more names can group when their family and linking conditions match. Other names stay separate. These labels cover the listed names, not every monster in that family or the monsters currently nearby. Hover for names or open **Target details** for the full list. Under **Aggro**, turn off **Group names by family** to keep each name separate, or use `/checkmate linkfamilies off`. **Most entries shown** applies after grouping.

Under **Display > Overlay options**, **Show overlay** lets you choose **Off**, **Any targeted monster** or **Only after checking**. It hides for the map, cutscenes and hidden game interface according to its settings. Hold Shift to move it or change its width when it is unlocked. Missing pictures leave readable text; weapon names and percentages stay visible even with Icons only.

**Escape closes overlay** is in the same section and starts off. Turn it on to hide the overlay with Escape, including during combat. It stays hidden until your next manual `/check` reply arrives, even if you switch targets. This works with either overlay mode and does not clear saved readings or change your settings. Settings, text fields and dropdowns get Escape first. Escape still works in the game as usual. You can also use `/checkmate overlayescape on` or `off`.

## Understand estimates and refresh readings

The bundled monster data comes from Phoenix revision [`bad97fd681`](https://github.com/phoenixffxi/Phoenix/commit/bad97fd68132cbece5083f75a51b892dc6915b28). It describes that source, not hidden fight state or a live server lookup. Later server changes can make it stale. `/checkmate info` shows the addon version, source revision and content settings. It checks the shared data files and current zone for missing or mixed revisions and content settings. It cannot verify the running server's deployed revision.

- **Exact level, range or unknown:** a `/check` or widescan can supply a level. Otherwise a source range may be available. A monster's level is forgotten when its observed identity dies, leaves sight or the zone changes.
- **Monsters without an entry:** combat estimates use typical ranges for that level from the bundled Phoenix data. These are fallback ranges, not known stats for that individual monster.
- **Ranges and `~`:** a range reflects missing or varying inputs. `~` can mark a midpoint or an estimate affected by a known uncertainty. Hover the number for its reason.
- **The `?` on Weaknesses:** those stored values can change during the fight. You can hide the Elements marker without removing its explanation from hover help.
- **Unknown:** the source or client does not establish the answer. It does not mean no, safe, immune or unavailable.
- **Source maximums:** HP and MP are estimated maximums for the level or range, not current remaining HP or MP. They follow the traits and modules enabled in the bundled source. Phoenix's current tracked module list leaves some moved era trait overrides unloaded; a server with different local settings can have different values.

Spawn details can show a supported era NM timer window, including the delay set during initialization or after despawn. Saved timers and scripted conditions can affect it. This is source information, not a countdown or a claim that the monster is ready to spawn.

### Combat inputs and stat replies

Hit rate, off-hand hit rate, ranged hit rate and Evade can appear in either display. Enable their Overlay switches under Display. They fill in after your manual `/check` receives its stat reply. If your gear, buffs or stats change, the overlay keeps the last calculated numbers with a **Check again** note. Their hover help keeps the original inputs and reply age. Another `/check` refreshes them. HP and TP changes add an estimate marker because conditional bonuses may have changed. The passive overlay never requests stats.

Checked numbers have no time limit. The monster dying or leaving sight clears its saved readings. Zoning, turning the overlay off or resetting settings clears all saved readings. Turning off **Keep readings when switching targets** also clears them when you change targets.

Choose **Only after checking** to show a monster after your manual `/check` reply arrives. Turn on **Keep readings when switching targets** to see a checked monster again when you retarget it. With it off, check again after changing targets. `/checkmate overlaychecked on` selects this behavior while the overlay is enabled. Settings previews still work.

Combat numbers use the inputs available when the result is built. A `/checkparam` reading is a snapshot; later gear, buffs, debuffs or fight changes can affect it. Magic hover help names the selected spell and explains whether its percentage means landing at all or doing full, unresisted damage.

**Crit taken** shows how often a normal hit that lands is critical. Monsters without normal swings show **(TP moves)** or **(no swings)**. A percentage beside either label applies to counters that land. Hover the row for the attack type and any inputs used.

Choose the row for chat, overlay or both under **Display > Rows**. **Target details** and **Copy details** follow the switch for the result you are viewing. The chat estimate and its inputs stay with your `/check`, even if the line waits for a stat reply. The overlay updates as your inputs change.

Under **Magic**, **Include known gear and merits** controls the manual accuracy field. With it on, enter only bonuses checkmate has not already counted, such as food. With it off, enter your complete direct magic accuracy bonus from gear, food and merits. Skills and attributes are counted separately in either mode. Do not add bonuses already included automatically a second time.

Status spells tied to a resist trait skip the monster's elemental magic evasion. Other evasion and resistance rules still apply. Troubadour merits reduce its recast on Phoenix; they do not add song accuracy.

Merit ranks arrive when you zone or spend points. They are read even when the related chat and overlay rows are off. After updating Checkmate, reload the addon and zone once to read the supported ranks.

The **Merits** sliders change supported estimates without changing your character. Skill and attribute totals already include merits, so Checkmate replaces the observed contribution with your selected one. Zone once to establish the baseline. Without it, the current client total stays in use and the details explain why. Your actual Attack, Accuracy and Evasion from `/checkparam` stay as received; weapon-skill, Evasion and STR rank choices do not rewrite those readings. Level and job limits still apply. Merits are saved per character and are left out of profiles.

### pDIF

Choose the pDIF rows and their display mode under **Combat**. They start off. Ratio mode includes the Attack and Defense inputs: 558 Attack against 365 Defense gives a ratio of 1.53. Range mode shows the possible multiplier for ordinary, noncritical attacks. It is not average or final damage, and does not describe weapon skills. Hover help keeps both views and explains the curve cap.

pDIF uses your Attack from the stat reply and the monster's bundled Defense for its known level or range. After your inputs change, the overlay keeps that monster's last calculated estimate with a **Check again** note. It does not combine the old Attack with your new gear or stats. Scripted Defense changes and observed Defense effects keep their warnings; values that were never known stay unknown. Where the source cannot establish the server's level-correction setting, the range covers both possibilities and says so.

### Shield block and Parry

**Shield block** and **Parry** start off and have separate chat and overlay switches under **Combat > Defense**. They read your current skills and gear without requesting stats. Shield block uses your equipped shield, Shield skill and the monster's combat skill rating. Parry uses your weapon, Parrying skill, supported bonuses and the monster's level. Gear bonus coverage follows Phoenix's level-75 cap. Hover help names the inputs and any missing conditions.

These are chances when the attack reaches an eligible block or parry roll. Both require you to face the attacker and be able to act; parrying also requires you to be engaged. Blocking reduces damage. Parrying avoids the hit. The percentages do not add to Evade or describe your total damage avoidance. Known reasons, such as **No shield equipped** or an unsupported job, appear on the row. Unreadable inputs still say **unknown**. Monsters without ordinary swings explain why the estimate is unavailable. Unresolved bonuses keep an estimate marker and explanation.

### Weaknesses, spawn rules and loot

Weapon percentages describe the target's damage-type multiplier, not your final damage. General melee and ranged damage changes, absorption and nullification have separate entries. Attack, defense, shields and other effects still matter. Magical, hybrid and formless attacks can follow different rules.

Spawn notes include supported time, weather and ferry deck conditions. PH details show the supported lottery chance, conditions and cooldown. For native lottery slots, a kill permits the next roll once the slot is empty and eligible. The NM's cooldown starts after its defeat; a natural despawn alone does not open another roll.

A native slot can share several PHs or NMs. Any listed PH can roll any eligible NM in that slot, with only one member up at a time. Time, weather and other spawn checks still apply. Scripted lotteries can have their own cooldown and server-setting rules. These notes do not show an open spawn window or a live countdown.

Drops retain script and EXP conditions. Steal also depends on an item being available and your ability to receive it.

## Filter Dangers and read move details

Dangers lists supported debuffs, critical-hit moves and other notable threats from the monster's source moves. Normal attacks can appear when a supported harmful additional effect is present. Conditional critical hits keep their conditions; ordinary swing crit chance is shown by Crit taken.

Use category filters and the move limit to keep the chat and overlay short. Target details keeps the full enabled list. Move help can include source targeting, activation distance, effect radius, shadow behavior and supported removal options. A source distance is not a safe distance, and a listed removal option is not a guarantee.

`No listed threats` means none were found in the resolved source list for the known level or range. `Move list unresolved` or `list incomplete` means moves may be missing. None of these predicts the next action or makes a safety promise.

## Find and track BLU spells

The Blue Magic row combines **Learnable spells** with an optional **Unresisted spell chance** estimate. Select them separately for chat and overlay. Magic's gear, merit and accuracy options apply to Unresisted spell chance, not Learning chance.

Possible learnable spells come from the monster's supported source move list. Your client's spellbook supplies **known**, **not learned** or **spellbook unknown**. **Show only unlearned spells** hides confirmed known spells from the readout; unreadable entries stay visible. A resolved list with no learnable spells says so. Incomplete lists keep their known candidates and explain the gap.

**Show skill status in overlay** adds **Skill met: 25/20**, **Skill too low: 15/20** or **Skill unknown** beside each spell. The first number is your current skill; the second is the minimum required. It is off by default. To enable it through the menu:

1. Type `/checkmate` and open **Blue Magic**.
2. Enable **Show Blue Magic row** in the **Overlay** column.
3. Enable **Learnable spells** in the **Overlay** column.
4. Turn on **Show skill status in overlay**.

If the overlay itself is off, enable it under **Display > Overlay options**. You can also use `/checkmate blueskill on|off` for the skill option.

The comparison uses your actual Blue Magic skill from the game and updates as it changes; manual merit choices do not change it. **Skill unknown** means the current skill or the spell's requirement could not be read. **Skill met** means you meet that spell's skill requirement. It does not guarantee learning; the other conditions still apply. **Not learned** only means the spell is missing from your spellbook.

**Show learning requirements** adds minimum Blue Magic skill and the inputs read with the result to hover help and Target details. These are a snapshot. The monster must use the move, the server checks the other conditions on defeat, and learning still has a chance to fail. A spell's casting level is not a minimum learning level. Phoenix sets the skill minimum 29 points below the Blue Magic skill cap at the spell's level, with a floor of 0.

**Learning chance**, in the Blue Magic tab, shows the base 33% chance plus supported learning gear you currently have equipped. At their required levels, Magus Bazubands add 10 percentage points and Magus Bazubands +1 add 11. The percentage and gear stay visible while the section is open. The nested **Learning requirements** starts closed; open it for the conditions. This is the chance for an eligible attempt, not a guarantee that this monster will teach you a spell. You must be alive on main-job Blue Mage, meet the actual skill requirement, be within 100 yalms, and receive kill credit with your party or alliance. The monster must have used an unlearned move, and Call for Help prevents learning. There is at most one attempt per defeat. Blue Magic skill merits can help meet the skill requirement; they do not increase Learning chance directly. Manual merit choices do not change the actual skill shown in learning requirements.

**Unresisted spell chance** estimates whether a magical BLU spell avoids a resist. It is separate from learning. **Show Blue Magic row** controls whether the row appears in chat or the overlay. A hidden column says **Row hidden** and dims its component choices, keeping their selections for when you turn it back on. If the overlay itself is off, enable it under **Display > Overlay options** too.

**Show observed move use** can mark a completed move as seen. Misses and resists count; ready messages and interruptions do not. Not observed can mean the move happened before tracking began or out of view. Tracking starts off and does not establish learning eligibility.

**Spell finder** works without a selected monster. Choose a spell, then search its possible monsters and zones. It keeps exact source level ranges and known spawn or fight conditions. **Find only unlearned spells** filters the finder independently of the readout. You can also filter by your current zone. Long lists show 20 results per page. Previous and Next move between pages; changing a filter returns to the first page. **Copy places** still copies every matching location.

The finder uses enabled content and supported spawn or encounter routes in the bundled Phoenix data. Places without an established route are left out. It does not check whether a monster is alive or whether the live server has changed. A missing entry does not mean the spell cannot be learned from that monster.

## Read Effects and pet estimates

Effects tracks buffs and debuffs from spells, weapon skills, job abilities, pet moves, items, weapon and ammunition added effects, and spikes. This includes nearby players and their avatars, jug pets, automatons and charmed monsters. It reads applications and removals reported to your client, including DRK Absorb spells, and estimates supported effects that the action does not report separately.

Timers use Phoenix's duration for that action, including pet and gaze moves. Pet and monster versions of the same move can have different durations. A resist, missing input or early removal can change the estimate. An effect with no supported duration shows without a countdown and clears after three minutes, or sooner if a removal is reported.

Bind stays listed after damage because the client may not report whether it broke. Hover explains when damage may have broken it. A reported removal or the original timer clears it.

Tracking works entirely in the addon. Hover shows whether the game confirmed the effect or checkmate estimated it from an action, including any required merits, buffs or attachments. Effect names have no question marks. An estimated effect may not be active; it does not change combat calculations or replace a confirmed effect. Break timers use Phoenix's duration at 1,000 TP, before resists; the TP actually used is unknown.

Moves with more than one effect keep them separate, such as Lunar Cry's Accuracy Down and Evasion Down. Feint is tracked from its use through the next landed ordinary attack. Your Penance and Tomahawk estimates use merit ranks read from the game when you zone; manual merit choices cannot enable those effects. Other players' hidden ranks and conditions stay explained in hover help.

Effects can only use what your client sees. Actions before tracking began or outside its range, unreported removals and hidden results can leave the list incomplete. No observed effects means there are no matching observations, not that the monster has no effects.

Pet estimates depend on pet type, level and available parameters. A pet's overlay row reuses a valid reading for that pet and target. A manual `/check` can refresh its stats; the passive overlay never requests parameters. Changing pets or losing the observed target invalidates the old reading.

The Pet row supports jug pets, charmed monsters, wyverns and automatons. Avatars and spirits have no Pet readout. Charmed monsters use their monster data; the other supported types use `/checkparam <pet>`.

A pet already out when checkmate loads can have a wide level range because the addon did not see its summon inputs. A jug's later level rolls cannot exceed its original rolled level, and a stat reply does not reveal that original cap. Starting or ending Level Sync does not recover an unseen jug summon.

For a fresh summon estimate, keep checkmate loaded while you dismiss the pet and summon a new one, then manually `/check` a monster to refresh its stats. This lets checkmate observe the new summon inputs. The result can still be a range because of the random jug level roll or missing merit information.

## Use commands

Use commands for quick changes or to open a settings view. `/checkmate preset <name>` applies a starter preset, `/checkmate undo` restores the last settings change, and `/checkmate resetsection <tab>` resets one section. `/checkmate preview` and `/checkmate details` open those views. `/checkmate help <topic>` lists the commands for a tab, and the settings help gives their exact forms.

| Command | Purpose |
|---|---|
| `/checkmate` | Open or close settings. |
| `/checkmate help` | Show help topics and common commands. |
| `/checkmate sample` | Print an example using your settings. |
| `/checkmate pdifmode range\|ratio\|both` | Choose what the pDIF rows display. |
| `/checkmate info` | Show addon and bundled-source information. |
| `/checkmate show <part>` / `hide <part>` | Enable or disable a chat row. |
| `/checkmate overlayshow <part>` / `overlayhide <part>` | Enable or disable an overlay row. |
| `/checkmate overlay on\|off` | Show or hide the target overlay. |
| `/checkmate overlayescape on\|off` | Let Escape hide the overlay until your next manual `/check`. |
| `/checkmate blueskill on\|off` | Show or hide the skill status beside each BLU spell in the overlay. |
| `/checkmate label <part> <text>` | Change a row label. Use `""` for no label. |
| `/checkmate newline <part> on\|off` | Set a row's chat line break. |
| `/checkmate move <part> up\|down` | Change row order. |
| `/checkmate abbreviations on\|off` | Use abbreviations in chat. |
| `/checkmate overlayabbreviations on\|off` | Use abbreviations in the overlay. |
| `/checkmate tab "Blue Magic" off` | Hide a settings tab without disabling its features. |
| `/checkmate tabs all` | Restore every settings tab. |
| `/checkmate replace off` | Keep the game's original `/check` line. |
| `/checkmate reset` | Reset this character's settings. Repeat within 10 seconds to confirm; saved profiles remain. |

Help topics are `display`, `combat`, `merits`, `aggro`, `magic`, `blue`, `weaknesses`, `pets`, `monster`, `drops`, `effects`, `abbreviations`, `appearance`, `profiles` and `presets`. The older `numbers`, `printout` and `overlay` names still work in commands.

## What checkmate reads, sends and saves

checkmate uses the monster data bundled with it, your local client state and packets the client already receives. Passive overlay updates, Effects, Blue tracking and the spell finder send no game commands or requests.

After a manual `/check`, enabled hit, off-hand, ranged, evade or pDIF calculations can request `/checkparam <me>`. Rows enabled only in the active overlay can use this request too. All player rows share one request; off-hand and ranged need the relevant weapon equipped. The Pet row in either display can request `/checkparam <pet>` for supported pet types. These requests wait between checks and only their own replies are hidden. If other checks keep a request from going out, Checkmate shows the details it has after five seconds. A parameter command you type yourself remains visible. The passive overlay never sends a parameter request.

Checkmate prints in chat when you check a monster from the game's menu, keyboard shortcut or `/check`. Automatic checks leave your saved readings alone.

For HeadsUp's **Auto-Check Mobs**, keep **Replace the game's /check line** enabled under **Display** and at least one chat row on. Checkmate hides the game's replies to your checks and automatic monster checks it recognizes. Turn replacement off or use `/checkmate replace off` to keep the game's replies. With every chat row off, the game's replies stay visible. Other addons that print their own check messages or request parameters can still add output.

Settings and profiles stay in Ashita's configuration folder. checkmate does not upload them. Shared profiles are replaced only after a new file has been written successfully; a failed save keeps the previous profiles.

## Source and license

Monster data and calculations are based on the [Phoenix server source](https://github.com/phoenixffxi/Phoenix). The original weapon-type icons come from [BG Wiki's Damage Type page](https://www.bg-wiki.com/ffxi/Damage_Type); their source notes and license limits are in [SOURCES.txt](../checkmate/assets/weapons/SOURCES.txt). Other item and status pictures come from your game client.

checkmate is licensed under [GNU GPL v3.0](../LICENSE). Every release includes the license. The GPL notice does not claim a license for the third-party weapon icons. See [CHANGELOG.md](../CHANGELOG.md) for release changes and [tools/README.txt](../tools/README.txt) for rebuilding the source data.

Author: Kipling.

[Back to the top](#checkmate-guide) | [Back to the overview](../README.md)
