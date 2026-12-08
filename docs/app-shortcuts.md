# App shortcuts

Built-in keyboard shortcuts of the launcher apps in use (DMS launcher history + apps
opened by keybind), collected 2026-12-08 from each app's installed files, its CLI
command list, upstream source or official docs. Every section says its source;
entries marked "(from memory, unverified)" come from general knowledge only.
System-wide shortcuts (niri, fish, alacritty overrides) come from `shortcuts`.
Games, launch scripts (Battle.net, Windows VM, Unsloth Studio) and apps no longer
installed are not listed. ⚠ P/O marks a binding on P or O.

## P and O without a modifier

| App | Where | Keys |
|---|---|---|
| SolidCraft | sketch | **P** = Project, **O** = Offset (read from `solidcraft-cli commands`) |
| FreeCAD | Sketcher | **P** = parallel constraint, **O** = point-on-object constraint; anywhere: V then O / V then P = orthographic / perspective view |
| rmpc | anywhere | **p** = pause/play; **o** then **p** = decoders, **o** then **o** = outputs (read from `rmpc config`) |
| cliamp | anywhere | **p** = playlist manager, **o** = file browser |
| Thunderbird | message list | **P** = previous unread message |
| Bambu Studio | 3D view | **P** = paint seam gizmo |
| Quiver Launcher | item focused | **O** = options menu |
| PhotoCraft | Select Mask | **O** = onion skin, **P** = show original (partly verified) |
| VectorCraft | canvas | **P** probably Pen tool (unverified) |
| Nautilus, Dux Files | file list | P/O start type-ahead (jump to a name) |

## Craft suite

Mod = Ctrl on Linux (Cmd in GridCraft/PhotoCraft/VectorCraft tables = same Mod key, i.e. Ctrl on Linux; assumed from the shared craft UI toolkit, not tested). Lists are every shortcut in the app's own command registry (`<app>-cli commands`), not a curated subset; the 10-30 most common ones are in the Main block.

No user keymap overrides found: photocraft `alternateShortcuts` = {} in ~/.config/photocraft/preferences.json; wordcraft `[keyboard]` empty in ~/.config/wordcraft/config.toml; vectorcraft/gridcraft/mailcraft/pdfcraft configs hold no shortcut keys.

### MailCraft
Source: `mailcraft-cli commands --json` (the app's command registry, read-only; /usr/bin/mailcraft-cli), README /usr/share/doc/mailcraft/README.md says keyboard "works the grid as it does in Outlook".
Main: Mod+N new email, Mod+R reply, Mod+Shift+R reply all, Mod+F forward, Mod+Enter / Alt+S send, Delete, Backspace archive, Mod+Q / Mod+U mark read/unread, Mod+1..4 Mail/Calendar/People/Tasks, Mod+E / F3 search, F9 send/receive. No letter-only keys; no plain P or O. Mod+O = Open Mailbox (not a letter-only key).
| Key | Action |
|---|---|
| `Mod+O` | Open Mailbox (`file.open`) |
| `Mod+Shift+S` | Save Mailbox (`file.save`) |
| `Mod+Z` | Undo (`edit.undo`) |
| `Mod+Y / Mod+Shift+Z` | Redo (`edit.redo`) |
| `Mod+A` | Select All (`mail.selectAll`) |
| `ArrowDown / Shift+ArrowDown` | Next Message (`mail.next`) |
| `ArrowUp / Shift+ArrowUp` | Previous Message (`mail.previous`) |
| `Home / Shift+Home` | First Message (`mail.first`) |
| `End / Shift+End` | Last Message (`mail.last`) |
| `PageDown / Shift+PageDown` | Page Down (`mail.pageDown`) |
| `PageUp / Shift+PageUp` | Page Up (`mail.pageUp`) |
| `ArrowRight` | Expand Conversation (`mail.expandConversation`) |
| `ArrowLeft` | Collapse Conversation (`mail.collapseConversation`) |
| `Delete / Mod+D` | Delete (`mail.delete`) |
| `Shift+Delete` | Delete Permanently (`mail.deletePermanently`) |
| `Backspace` | Archive (`mail.archive`) |
| `Mod+Shift+V` | Move to Folder (`mail.move`) |
| `Mod+Shift+Y` | Copy to Folder (`mail.copy`) |
| `Mod+Q` | Mark as Read (`mail.markRead`) |
| `Mod+U` | Mark as Unread (`mail.markUnread`) |
| `Insert` | Follow Up (`mail.flag`) |
| `Mod+Alt+J` | Not Junk (`mail.notJunk`) |
| `Mod+N` | New Email (`mail.new`) |
| `Mod+R` | Reply (`mail.reply`) |
| `Mod+Shift+R` | Reply All (`mail.replyAll`) |
| `Mod+F` | Forward (`mail.forward`) |
| `Mod+Alt+F` | Forward as Attachment (`mail.forwardAsAttachment`) |
| `Mod+K` | Check Names (`compose.checkNames`) |
| `Mod+Enter / Alt+S` | Send (`compose.send`) |
| `Mod+S` | Save Draft (`compose.saveDraft`) |
| `Escape` | Close Message (`compose.close`) |
| `Mod+Shift+G` | Word Count (`review.wordCount`) |
| `F7` | Spelling & Grammar (`review.spelling`) |
| `Mod+Y` | Go to Folder (`folder.select`) |
| `Mod+Shift+E` | New Folder (`folder.new`) |
| `F2` | Rename Folder (`folder.rename`) |
| `Mod+1` | Mail (`view.mail`) |
| `Mod+2` | Calendar (`view.calendar`) |
| `Mod+3` | People (`view.people`) |
| `Mod+4` | Tasks (`view.tasks`) |
| `Mod+E / F3` | Search (`view.search`) |
| `Mod+Alt+1` | Day (`view.day`) |
| `Mod+Alt+2` | Work Week (`view.workWeek`) |
| `Mod+Alt+3` | Week (`view.week`) |
| `Mod+Alt+4` | Month (`view.month`) |
| `Mod+G` | Go to Date (`view.goToDate`) |
| `Mod+Plus` | Zoom In (`view.zoomIn`) |
| `Mod+Minus` | Zoom Out (`view.zoomOut`) |
| `Mod+0` | Actual Size (`view.zoomReset`) |
| `Mod+Shift+A` | New Appointment (`calendar.new`) |
| `Mod+Shift+Q` | New Meeting (`calendar.newMeeting`) |
| `Mod+Alt+R` | Reply with Meeting (`calendar.fromMessage`) |
| `Mod+A` | Select All (`calendar.selectAll`) |
| `Mod+Shift+C` | New Contact (`people.new`) |
| `Mod+Shift+K` | New Task (`tasks.new`) |
| `F9` | Send/Receive All Folders (`sync.request`) |

### PdfCraft
Source: /usr/bin/pdfcraft strings only (no `commands` CLI; in-app Help > Keyboard shortcuts = `help.shortcuts` is the authoritative list). LOW reliability: the table is embedded as `id Label <key>` runs where a bare trailing letter looks like Cmd(Ctrl)+letter, but run boundaries are ambiguous. Items marked ? are guesses from that parse.
| Key | Action |
|---|---|
| `Ctrl+O` | Open (file.open) |
| `Ctrl+W` | Close file (file.close) |
| `Ctrl+Z` / `Ctrl+Shift+Z` | Undo / Redo (edit.undo/redo) |
| `Ctrl+X` `Ctrl+C` `Ctrl+V` `Ctrl+A` | Cut / Copy / Paste / Select all |
| `Delete` / `Backspace` | edit.delete |
| `Ctrl+G` / `F3` | Find Next (text editor) |
| `Ctrl+Shift+G` | Find Previous |
| `Ctrl+T` | Mark page verified (OCR review) / character panel (text editor) |
| `F8` / `Shift+F8` | Next / previous uncertain word (OCR review) |
| `F4` | Show/hide side panel |
| `F8` | Toggle interface (view.toggle_interface) |
| `F11` | Full screen with menu bar |
| `F10`, `F6`, `Alt+F7`, `Alt+F8` | focus menu bar, previous pane, move window, size window |
| `Tab` / `Shift+Tab` | Show/hide panels (keep tools) / next tab(?) |
| `Ctrl+Shift+U` `Ctrl+Shift+B` `Ctrl+Shift+I` `Ctrl+Shift+/` | text editor: underline / faux bold / faux italic / strikethrough |
| `Ctrl+Shift+K` | text editor: all caps |
| `Ctrl+Alt+Shift+H` | text editor: hyphenate |
| `Alt+Up/Down` | leading less/more (text editor); with Ctrl more |
| `Alt+Left/Right` | tracking less/more (text editor) |
| `Ctrl+Enter` | text editor commit |
| `Ctrl+.` | text editor cancel |
| `Ctrl+Z` | Undo last review change |
| `Ctrl+0`? `Ctrl+B`? `Ctrl+R`?, `Ctrl+N`?, `Ctrl+J`?, `Ctrl+,`? | actual size?/add bookmark?/rulers?/go to page?/JavaScript console?/preferences? (bare trailing letters 0, B, R, N, J, `,` after those labels; unverified) |
| `[` / `]` | Previous / Next view (view.previous_view / next_view) |
| Page Up / Page Down / Ctrl+Up | previous / next page; up a folder level (file picker) |
No single-letter P or O binding found. (Ctrl+O = Open.)

### WordCraft
Source: `wordcraft-cli commands --json` (command registry). Word-compatible keymap; MCP server `wordcraft` failed to connect but the CLI worked.
Main: Mod+N/O/S/P/W, Mod+Z/Y, Mod+X/C/V, Mod+F find, Mod+H replace, Mod+B/I/U, Mod+L/E/R/J align, Mod+Alt+1/2/3 headings, F7 spelling, F12 save as, Mod+Shift+E track changes. No single plain letter keys (only Enter/Tab/arrows/F-keys/Delete/Backspace/Escape). No plain P or O. Related: Mod+O Open, Mod+P Print, Mod+Alt+P Print Layout, Mod+Alt+O Outline view, Mod+Shift+P Font Size, Alt+Shift+P Insert Page Field.
| Key | Action |
|---|---|
| `Enter` | New Paragraph (`text.newParagraph`) |
| `Shift+Enter` | Line Break (`text.lineBreak`) |
| `Mod+Enter` | Page Break (`text.pageBreak`) |
| `Mod+Shift+Enter` | Column Break (`text.columnBreak`) |
| `Tab` | Tab (`text.tab`) |
| `Shift+Tab` | Shift+Tab (`text.backTab`) |
| `Mod+Tab` | Tab Character (`text.insertTab`) |
| `Backspace` | Backspace (`text.backspace`) |
| `Delete` | Delete (`text.delete`) |
| `Mod+Backspace / Alt+Backspace` | Delete Previous Word (`text.deleteWordBack`) |
| `Mod+Shift+Backspace` | Delete Previous Sentence (`text.deleteSentenceBack`) |
| `Mod+Delete / Alt+Delete` | Delete Next Word (`text.deleteWordForward`) |
| `Mod+Shift+Space` | Nonbreaking Space (`text.nbsp`) |
| `Mod+Shift+-` | Nonbreaking Hyphen (`text.nbHyphen`) |
| `Mod+-` | Optional Hyphen (`text.optionalHyphen`) |
| `Alt+X` | Toggle Unicode Character (`text.toggleUnicode`) |
| `Mod+Alt+-` | Em Dash (`text.emDash`) |
| `Mod+Alt+C` | Copyright Sign (`text.copyright`) |
| `Mod+Alt+R` | Registered Sign (`text.registered`) |
| `Mod+Alt+T` | Trademark Sign (`text.trademark`) |
| `Mod+Alt+.` | Ellipsis (`text.ellipsis`) |
| `Left` | Left (`caret.left`) |
| `Right` | Right (`caret.right`) |
| `Up` | Up (`caret.up`) |
| `Down` | Down (`caret.down`) |
| `Mod+Left / Alt+Left` | Word Left (`caret.wordLeft`) |
| `Mod+Right / Alt+Right` | Word Right (`caret.wordRight`) |
| `Home` | Line Start (`caret.home`) |
| `End` | Line End (`caret.end`) |
| `Mod+Up / Alt+Up` | Paragraph Up (`caret.paraUp`) |
| `Mod+Down / Alt+Down` | Paragraph Down (`caret.paraDown`) |
| `Mod+Home` | Document Start (`caret.docStart`) |
| `Mod+End` | Document End (`caret.docEnd`) |
| `PageUp` | Page Up (`caret.pageUp`) |
| `PageDown` | Page Down (`caret.pageDown`) |
| `Mod+A` | Select All (`select.all`) |
| `Escape` | Collapse Selection (`select.collapse`) |
| `Mod+Shift+F8` | Column Selection (`select.column`) |
| `Mod+Z` | Undo (`edit.undo`) |
| `Mod+Y / Mod+Shift+Z` | Redo (`edit.redo`) |
| `Mod+X` | Cut (`edit.cut`) |
| `Mod+C / Mod+Insert` | Copy (`edit.copy`) |
| `Mod+F3` | Spike (`edit.spike`) |
| `Mod+Shift+F3` | Insert Spike (`edit.insertSpike`) |
| `Mod+V / Shift+Insert` | Paste (`edit.paste`) |
| `Mod+Shift+Alt+V` | Paste: Keep Text Only (`edit.pasteText`) |
| `Mod+F` | Find (`edit.find`) |
| `Mod+G / F3 / Shift+F4 / Mod+PageDown` | Find Next (`edit.findNext`) |
| `Mod+PageUp` | Find Previous (`edit.findPrevious`) |
| `Mod+H` | Find and Replace (`edit.findReplace`) |
| `Mod+Alt+G / F5` | Go To (`edit.goto`) |
| `Shift+F5 / Mod+Alt+Z` | Go Back (`edit.goBack`) |
| `Mod+Shift+C` | Copy Formatting (`edit.copyFormat`) |
| `Mod+Shift+V` | Paste Formatting (`edit.pasteFormat`) |
| `Mod+Alt+V` | Paste Special (`edit.pasteSpecial`) |
| `Mod+B` | Bold (`format.bold`) |
| `Mod+I` | Italic (`format.italic`) |
| `Mod+U` | Underline (`format.underline`) |
| `Mod+Shift+D` | Double Underline (`format.doubleUnderline`) |
| `Mod+Shift+W` | Underline Words Only (`format.wordUnderline`) |
| `Mod+Shift+X` | Strikethrough (`format.strikethrough`) |
| `Mod+=` | Subscript (`format.subscript`) |
| `Mod+Shift+=` | Superscript (`format.superscript`) |
| `Mod+Shift+A` | All Caps (`format.allCaps`) |
| `Mod+Shift+K` | Small Caps (`format.smallCaps`) |
| `Mod+Shift+H` | Hidden (`format.hidden`) |
| `Mod+Shift+F` | Font (`format.font`) |
| `Mod+Shift+P` | Font Size (`format.size`) |
| `Mod+Shift+. / Mod+Shift+>` | Increase Font Size (`format.growFont`) |
| `Mod+Shift+, / Mod+Shift+<` | Decrease Font Size (`format.shrinkFont`) |
| `Mod+]` | Grow Font 1 Point (`format.growFont1`) |
| `Mod+[` | Shrink Font 1 Point (`format.shrinkFont1`) |
| `Mod+Alt+H` | Text Highlight Color (`format.highlight`) |
| `Shift+F3` | Change Case (`format.changeCase`) |
| `Mod+Space` | Reset Character Formatting (`format.resetChar`) |
| `Mod+D` | Font Dialog (`format.fontDialog`) |
| `Mod+L` | Align Left (`para.alignLeft`) |
| `Mod+E` | Center (`para.alignCenter`) |
| `Mod+R` | Align Right (`para.alignRight`) |
| `Mod+J` | Justify (`para.justify`) |
| `Mod+Shift+J` | Distributed (`para.distribute`) |
| `Mod+M` | Increase Indent (`para.indent`) |
| `Mod+Shift+M` | Decrease Indent (`para.outdent`) |
| `Mod+T` | Hanging Indent (`para.hangingIndent`) |
| `Mod+Shift+T` | Reduce Hanging Indent (`para.removeHanging`) |
| `Mod+1` | Single Spacing (`para.single`) |
| `Mod+2` | Double Spacing (`para.double`) |
| `Mod+5` | 1.5 Line Spacing (`para.oneAndHalf`) |
| `Mod+0` | Add Space Before Paragraph (`para.addSpaceBefore`) |
| `Mod+Q` | Reset Paragraph Formatting (`para.reset`) |
| `Mod+Shift+N` | Normal Style (`para.normal`) |
| `Mod+Alt+1` | Heading 1 (`para.heading1`) |
| `Mod+Alt+2` | Heading 2 (`para.heading2`) |
| `Mod+Alt+3` | Heading 3 (`para.heading3`) |
| `Mod+Shift+L` | Bullets (`para.bullets`) |
| `Alt+Shift+Up` | Move Paragraph Up (`para.moveUp`) |
| `Alt+Shift+Down` | Move Paragraph Down (`para.moveDown`) |
| `Alt+Shift+Left` | Promote (`para.promote`) |
| `Alt+Shift+Right` | Demote (`para.demote`) |
| `Mod+Alt+Shift+S` | Styles Pane (`styles.pane`) |
| `Mod+Shift+S` | Apply Styles (`styles.apply`) |
| `Shift+F1` | Style Inspector (`styles.inspector`) |
| `Mod+Shift+8 / Mod+8` | Show/Hide ¶ (`view.marks`) |
| `Mod+Alt+P` | Print Layout (`view.printLayout`) |
| `Mod+Alt+N` | Draft (`view.draft`) |
| `Mod+Alt+O` | Outline (`view.outline`) |
| `Mod+Alt+S` | Split (`view.split`) |
| `F11` | Full Screen (`view.fullScreen`) |
| `Alt+Shift+=` | Expand (`outline.expand`) |
| `Alt+Shift+-` | Collapse (`outline.collapse`) |
| `Alt+Shift+1` | Show Level 1 (`outline.showLevel1`) |
| `Alt+Shift+2` | Show Level 2 (`outline.showLevel2`) |
| `Alt+Shift+3` | Show Level 3 (`outline.showLevel3`) |
| `Alt+Shift+4` | Show Level 4 (`outline.showLevel4`) |
| `Alt+Shift+5` | Show Level 5 (`outline.showLevel5`) |
| `Alt+Shift+6` | Show Level 6 (`outline.showLevel6`) |
| `Alt+Shift+7` | Show Level 7 (`outline.showLevel7`) |
| `Alt+Shift+8` | Show Level 8 (`outline.showLevel8`) |
| `Alt+Shift+9` | Show Level 9 (`outline.showLevel9`) |
| `Alt+Shift+A` | Show All Levels (`outline.showAll`) |
| `Alt+Shift+L` | Show First Line Only (`outline.firstLineOnly`) |
| `Mod+K` | Link (`insert.link`) |
| `Mod+Shift+F5` | Bookmark (`insert.bookmark`) |
| `Mod+F9` | Field (`insert.field`) |
| `Alt+Shift+D` | Insert Date Field (`insert.dateField`) |
| `Alt+Shift+T` | Insert Time Field (`insert.timeField`) |
| `Alt+Shift+P` | Insert Page Field (`insert.pageField`) |
| `Alt+=` | Equation (`insert.equation`) |
| `Mod+Alt+M` | New Comment (`review.newComment`) |
| `Mod+Shift+E` | Track Changes (`review.trackChanges`) |
| `Mod+Shift+G` | Word Count (`review.wordCount`) |
| `F7 / Alt+F7` | Spelling & Grammar (`review.spelling`) |
| `Shift+F7` | Thesaurus (`review.thesaurus`) |
| `Mod+N` | New (`file.new`) |
| `Mod+O / Mod+F12 / Mod+Alt+F2` | Open (`file.open`) |
| `Mod+S / Shift+F12 / Alt+Shift+F2` | Save (`file.save`) |
| `F12 / Alt+F2` | Save As (`file.saveAs`) |
| `Mod+P / Mod+Shift+F12 / Mod+F2 / Mod+Alt+I` | Print (`file.print`) |
| `Mod+W / Mod+F4` | Close (`file.close`) |
| `Mod+Alt+F` | Insert Footnote (`references.footnote`) |
| `Mod+Alt+D` | Insert Endnote (`references.endnote`) |
| `Alt+Shift+> / Alt+Shift+.` | Next Footnote (`references.nextFootnote`) |
| `F9` | Update Field (`references.updateFields`) |
| `Alt+F9` | Field Codes (`view.fieldCodes`) |
| `Shift+F9` | Toggle Field Codes (`fields.toggleCode`) |
| `Mod+Shift+F9` | Unlink Fields (`fields.unlink`) |
| `Mod+F11` | Lock Fields (`fields.lock`) |
| `Mod+Shift+F11` | Unlock Fields (`fields.unlock`) |
| `Alt+F1` | Next Field (`fields.next`) |
| `Shift+F11 / Alt+Shift+F1` | Previous Field (`fields.previous`) |
| `Alt+Shift+E` | Edit Recipient List (`mailings.editRecipients`) |
| `Alt+Shift+F` | Insert Merge Field (`mailings.insertField`) |
| `Alt+Shift+K` | Preview Results (`mailings.preview`) |
| `Alt+Shift+N` | Finish & Merge (`mailings.finish`) |
| `Alt+Shift+M` | Print Documents (`mailings.printDocuments`) |
| `Alt+Shift+I` | Mark Citation (`references.markCitation`) |
| `Alt+Shift+X` | Mark Entry (`references.markEntry`) |
| `F4` | Repeat (`edit.repeat`) |
| `Alt+F8` | Macros (`tools.macros`) |
| `Alt+Q` | Search (`tools.search`) |
| `Alt+F3` | AutoText (`insert.autoText`) |
| `Alt+Shift+R` | Link to Previous (`layout.linkToPrevious`) |
| `F8` | Extend Selection (`select.extend`) |
| `Mod+Alt+Space` | Read Aloud (`review.readAloud`) |

### GridCraft
Source: `gridcraft-cli commands --json` (registry). Cmd = Ctrl on Linux (assumed). Excel-compatible. Single no-modifier keys: Space (toggle checkbox in a checkbox cell), Delete, Escape, F2/F3/F7/F9. No plain P or O.
| Key | Action |
|---|---|
| `Cmd+N` | New Workbook (`file.new`) |
| `Cmd+O` | Open… (`file.open`) |
| `Cmd+S` | Save (`file.save`) |
| `Cmd+Shift+S` | Save As… (`file.saveAs`) |
| `Cmd+W` | Close (`file.close`) |
| `Ctrl+Enter` | Fill Range With Input (`range.fill`) |
| `Ctrl+.` | Next Corner of Selection (`selection.nextCorner`) |
| `Cmd+A` | Select All (`edit.selectAll`) |
| `Ctrl+Shift+8` | Select Current Region (`selection.currentRegion`) |
| `Shift+Space` | Select Entire Row (`selection.row`) |
| `Ctrl+Space` | Select Entire Column (`selection.column`) |
| `Ctrl+G` | Go To… (`edit.goTo`) |
| `Cmd+Z` | Undo (`edit.undo`) |
| `Cmd+Y` | Redo (`edit.redo`) |
| `Cmd+C` | Copy (`edit.copy`) |
| `Cmd+X` | Cut (`edit.cut`) |
| `Cmd+V` | Paste (`edit.paste`) |
| `Ctrl+Alt+V` | Paste Special… (`edit.pasteSpecial`) |
| `Escape` | Cancel Copy (`edit.clearClipboard`) |
| `Delete` | Clear Contents (`edit.clearContents`) |
| `Cmd+D` | Fill Down (`edit.fillDown`) |
| `Cmd+R` | Fill Right (`edit.fillRight`) |
| `Ctrl+E` | Flash Fill (`edit.flashFill`) |
| `Cmd+F` | Find… (`edit.find`) |
| `Ctrl+H` | Replace… (`edit.replace`) |
| `F2` | Edit Cell (`edit.beginEdit`) |
| `Cmd+B` | Bold (`home.bold`) |
| `Cmd+I` | Italic (`home.italic`) |
| `Cmd+U` | Underline (`home.underline`) |
| `Cmd+Shift+X` | Strikethrough (`home.strikethrough`) |
| `Cmd+Shift+>` | Increase Font Size (`home.increaseFontSize`) |
| `Cmd+Shift+<` | Decrease Font Size (`home.decreaseFontSize`) |
| `Cmd+1` | Format Cells… (`home.formatCells`) |
| `Cmd+L` | Align Left (`home.alignLeft`) |
| `Cmd+E` | Center (`home.alignCenter`) |
| `Ctrl+Alt+Tab` | Increase Indent (`home.increaseIndent`) |
| `Ctrl+Alt+Shift+Tab` | Decrease Indent (`home.decreaseIndent`) |
| `Ctrl+Shift+%` | Percent Style (`home.percent`) |
| `Cmd+9` | Hide Rows (`home.hideRows`) |
| `Cmd+0` | Hide Columns (`home.hideColumns`) |
| `Cmd+Shift+9` | Unhide Rows (`home.unhideRows`) |
| `Cmd+Shift+0` | Unhide Columns (`home.unhideColumns`) |
| `Ctrl+Shift+=` | Insert Sheet Rows (`home.insertRows`) |
| `Cmd+-` | Delete Sheet Rows (`home.deleteRows`) |
| `Shift+F11` | Insert Sheet (`home.insertSheet`) |
| `Ctrl+PageDown` | Next Sheet (`sheet.next`) |
| `Ctrl+PageUp` | Previous Sheet (`sheet.previous`) |
| `Cmd+T` | Table (`insert.table`) |
| `Cmd+K` | Link (`insert.link`) |
| `Shift+F2` | New Note (`review.newNote`) |
| `Cmd+Shift+F2` | New Comment (`review.newComment`) |
| `Ctrl+Shift+L` | Filter (`data.filter`) |
| `Alt+Shift+Right` | Group (`data.group`) |
| `Alt+Shift+Left` | Ungroup (`data.ungroup`) |
| `Cmd+Shift+T` | AutoSum (`formulas.autoSum`) |
| `Shift+F3` | Insert Function… (`formulas.insertFunction`) |
| `Cmd+F3` | Name Manager (`formulas.nameManager`) |
| `Cmd+Shift+F3` | Create from Selection (`formulas.createFromSelection`) |
| `F3` | Paste Names… (`formulas.pasteName`) |
| `Ctrl+[` | Select Precedents (`formulas.selectPrecedents`) |
| `Ctrl+]` | Select Dependents (`formulas.selectDependents`) |
| `Ctrl+`` | Show Formulas (`formulas.showFormulas`) |
| `F9` | Calculate Now (`formulas.calculateNow`) |
| `Shift+F9` | Calculate Sheet (`formulas.calculateSheet`) |
| `Ctrl+8` | Show Outline Symbols (`view.showOutlineSymbols`) |
| `Ctrl+6` | Show Objects (`view.showObjects`) |
| `Space` | Toggle Checkbox (`cell.toggleCheckbox`) |
| `F7` | Spelling (`review.spelling`) |
| `Alt+F5` | Refresh (`pivot.refresh`) |
| `Cmd+Alt+F5` | Refresh All (`data.refreshAll`) |
| `Ctrl+Alt+Shift+M` | Python Output (`python.output`) |
| `Cmd+P` | Print… (`file.print`) |

### PhotoCraft
Source: `photocraft-cli commands --json` (menu command shortcuts) + /usr/bin/photocraft strings for tool and Select-Mask keys. Menu-command table below is complete (111). Photoshop-style keymap.
Single-key bindings (commands): X swap colors, D default colors, Q quick mask, `[` `]` brush size, `,` `.` brushes, `/` lock transparent pixels, `\` layer mask overlay.
Tool keys (STRING PARSE, PARTIAL/low reliability: only some tools show a key; others not recoverable): V Move, L Lasso group / Selection Brush, W Magic Wand, C Crop, I Eyedropper, E Eraser, T Type, H Hand, Z Zoom, J Spot Healing, S Clone Stamp, U Rectangle/shapes, K Frame. Pen/Dodge/Brush/etc. letters (B, P, O, G ...) not recovered; likely Photoshop's (from memory, unverified: P Pen, O Dodge, B Brush, G Gradient).
Select Mask workspace keys (from the binary, id+label+key order, medium reliability): O Onion Skin ⚠ P/O, V Overlay, A On Black, T On White, K Black & White, Y On Layers, F Next View, J Show Edge, P Show Original ⚠ P/O, X Hide View, M Marching Ants; also `[` `]` smaller/larger, E toggle mode.
| Key | Action |
|---|---|
| `Cmd+N` | New… (`file.new`) |
| `Cmd+W` | Close (`file.close`) |
| `Cmd+Z` | Undo (`edit.undo`) |
| `Cmd+Shift+Z` | Redo (`edit.redo`) |
| `Shift+F5` | Fill… (`edit.fill`) |
| `Cmd+A` | All (`select.all`) |
| `Cmd+D` | Deselect (`select.deselect`) |
| `Cmd+Shift+I` | Inverse (`select.inverse`) |
| `Cmd+Shift+N` | Layer… (`layer.new.layer`) |
| `Cmd+G` | Group Layers (`layer.groupLayers`) |
| `Cmd+]` | Bring Forward (`layer.arrange.bringForward`) |
| `Cmd+[` | Send Backward (`layer.arrange.sendBackward`) |
| `Cmd+Shift+]` | Bring to Front (`layer.arrange.bringToFront`) |
| `Cmd+Shift+[` | Send to Back (`layer.arrange.sendToBack`) |
| `Cmd+Alt+G` | Create Clipping Mask (`layer.createClippingMask`) |
| `Cmd+Shift+U` | Desaturate (`image.adjustments.desaturate`) |
| `X` | Switch Foreground and Background Colors (`tools.swapColors`) |
| `D` | Default Foreground and Background Colors (`tools.defaultColors`) |
| `Cmd+L` | Levels… (`image.adjustments.levels`) |
| `Cmd+M` | Curves… (`image.adjustments.curves`) |
| `Cmd+U` | Hue/Saturation… (`image.adjustments.hueSaturation`) |
| `Cmd+B` | Color Balance… (`image.adjustments.colorBalance`) |
| `Cmd+Alt+Shift+B` | Black & White… (`image.adjustments.blackWhite`) |
| `Cmd+I` | Invert (`image.adjustments.invert`) |
| `Cmd+Alt+F` | Last Filter (`filter.lastFilter`) |
| `Cmd+Shift+.` | Increase Type Size (`type.increaseSize`) |
| `Cmd+Shift+,` | Decrease Type Size (`type.decreaseSize`) |
| `Cmd+Alt+Shift+.` | Increase Type Size by 10 (`type.increaseSizeMore`) |
| `Cmd+Alt+Shift+,` | Decrease Type Size by 10 (`type.decreaseSizeMore`) |
| `Cmd+Enter` | Make Selection from Path (`path.toSelection`) |
| `Cmd+Shift+Enter` | Add Path to Selection (`path.addToSelection`) |
| `Cmd+Alt+Enter` | Subtract Path from Selection (`path.subtractFromSelection`) |
| `Cmd+Alt+Shift+Enter` | Intersect Path with Selection (`path.intersectWithSelection`) |
| `Cmd+X` | Cut (`edit.cut`) |
| `Cmd+C` | Copy (`edit.copy`) |
| `Cmd+Shift+C` | Copy Merged (`edit.copyMerged`) |
| `Cmd+V` | Paste (`edit.paste`) |
| `Cmd+Shift+V` | Paste in Place (`edit.pasteSpecial.pasteInPlace`) |
| `Cmd+J` | Layer Via Copy (`layer.new.layerViaCopy`) |
| `Cmd+Shift+J` | Layer Via Cut (`layer.new.layerViaCut`) |
| `Cmd+Shift+E` | Merge Visible (`layer.mergeVisible`) |
| `Cmd+Shift+L` | Auto Tone (`image.autoTone`) |
| `Cmd+Alt+Shift+L` | Auto Contrast (`image.autoContrast`) |
| `Cmd+Shift+B` | Auto Color (`image.autoColor`) |
| `Cmd+Alt+Z` | Toggle Last State (`edit.toggleLastState`) |
| `Cmd+Shift+T` | Again (`edit.transform.again`) |
| `Cmd+Alt+Shift+T` | Transform Again on a Copy (`edit.transform.againCopy`) |
| `Cmd+Shift+K` | Color Settings… (`edit.colorSettings`) |
| `Cmd+Y` | Proof Colors (`view.proofColors`) |
| `Cmd+Shift+Y` | Gamut Warning (`view.gamutWarning`) |
| `Cmd+Alt+Shift+V` | Paste Into (`edit.pasteSpecial.pasteInto`) |
| `Cmd+Shift+D` | Reselect (`select.reselect`) |
| `Cmd+Shift+G` | Ungroup Layers (`layer.ungroupLayers`) |
| `Cmd+,` | Hide Layers (`layer.hideLayers`) |
| `/` | Lock Transparent Pixels (`layer.toggleLockTransparency`) |
| `Cmd+Alt+W` | Close All (`file.closeAll`) |
| `Cmd+Alt+P` | Close Others (`file.closeOthers`) |
| `F12` | Revert (`file.revert`) |
| `Cmd+Alt+S` | Save a Copy… (`file.saveACopy`) |
| `Cmd+Alt+Shift+O` | Open As… (`file.openAs`) |
| `Cmd+Alt+Shift+I` | File Info… (`file.fileInfo`) |
| `Cmd+Alt+A` | All Layers (`select.allLayers`) |
| `Cmd+Alt+Shift+F` | Find Layers (`select.findLayers`) |
| `Cmd+E` | Merge Layers (`layer.mergeLayers`) |
| `Cmd+/` | Lock Layers… (`layer.lockLayers`) |
| `Cmd+K` | General… (`edit.preferences.general`) |
| `Cmd+Alt+Shift+K` | Keyboard Shortcuts… (`edit.keyboardShortcuts`) |
| `Cmd+Alt+Shift+M` | Menus… (`edit.menus`) |
| `Cmd+Shift+F` | Fade… (`edit.fade`) |
| `Cmd+Alt+Shift+C` | Content-Aware Scale (`edit.contentAwareScale`) |
| `Alt+Backspace` | Fill with Foreground Color (`edit.fillForeground`) |
| `Cmd+Backspace` | Fill with Background Color (`edit.fillBackground`) |
| `Alt+Shift+Backspace` | Fill with Foreground Color, Preserve Transparency (`edit.fillForegroundPreserve`) |
| `Cmd+Shift+Backspace` | Fill with Background Color, Preserve Transparency (`edit.fillBackgroundPreserve`) |
| `Cmd+Alt+Backspace` | Fill from History (`edit.fillHistory`) |
| `[` | Decrease Brush Size (`tools.decreaseBrushSize`) |
| `]` | Increase Brush Size (`tools.increaseBrushSize`) |
| `Shift+[` | Decrease Brush Hardness (`tools.decreaseBrushHardness`) |
| `Shift+]` | Increase Brush Hardness (`tools.increaseBrushHardness`) |
| `,` | Previous Brush (`tools.previousBrush`) |
| `.` | Next Brush (`tools.nextBrush`) |
| `Shift+,` | First Brush (`tools.firstBrush`) |
| `Shift+.` | Last Brush (`tools.lastBrush`) |
| `Cmd+Alt+Shift+E` | Stamp Visible (`layer.stampVisible`) |
| `Cmd+Alt+E` | Stamp Down (`layer.stampDown`) |
| `Cmd+Shift+R` | Lens Correction… (`filter.lensCorrection`) |
| `Cmd+Alt+Shift+A` | Adaptive Wide Angle… (`filter.adaptiveWideAngle`) |
| `Cmd+Shift+A` | RAW Develop Filter… (`filter.cameraRaw`) |
| `Cmd+Alt+V` | Vanishing Point… (`filter.vanishingPoint`) |
| `Q` | Edit in Quick Mask Mode (`select.editInQuickMaskMode`) |
| `Cmd+2` | Target Composite Channel (`channel.target.composite`) |
| `Cmd+\` | Target Layer Mask (`channel.target.layerMask`) |
| `Cmd+Alt+2` | Load Luminosity (`select.loadLuminosity`) |
| `Cmd+3` | Target Channel 3 (`channel.target.slot3`) |
| `Cmd+4` | Target Channel 4 (`channel.target.slot4`) |
| `Cmd+5` | Target Channel 5 (`channel.target.slot5`) |
| `Cmd+6` | Target Channel 6 (`channel.target.slot6`) |
| `Cmd+7` | Target Channel 7 (`channel.target.slot7`) |
| `Cmd+8` | Target Channel 8 (`channel.target.slot8`) |
| `Cmd+9` | Target Channel 9 (`channel.target.slot9`) |
| `Cmd+Shift+X` | Liquify… (`filter.liquify`) |
| `Cmd+Alt+Shift+S` | Save for Web (Legacy)… (`file.export.saveForWebLegacy`) |
| `Cmd+P` | Print… (`file.print`) |
| `Cmd+Alt+Shift+P` | Print One Copy (`file.printOneCopy`) |
| `Alt+]` | Select Layer Above (`layer.selectAbove`) |
| `Alt+[` | Select Layer Below (`layer.selectBelow`) |
| `Alt+.` | Select Top Layer (`layer.selectTop`) |
| `Alt+,` | Select Bottom Layer (`layer.selectBottom`) |
| `Alt+Shift+]` | Add Layer Above to Selection (`layer.addAboveToSelection`) |
| `Alt+Shift+[` | Add Layer Below to Selection (`layer.addBelowToSelection`) |
| `\` | Toggle Layer Mask Overlay (`layer.toggleMaskOverlay`) |

### VectorCraft
Source: `vectorcraft-cli commands --json` (139 shortcuts; registry). Illustrator-style. Cmd = Ctrl on Linux (assumed). Tool hotkeys (V, A, P, ...) are NOT in the command registry (`tool.select` has no shortcut) and could not be recovered from the binary; in-app Help (F1) / Edit > Keyboard Shortcuts (Ctrl+Alt+Shift+K) shows them. Likely Illustrator defaults (from memory, unverified): V selection, A direct selection, P pen; O has no confirmed meaning. P as pen would be ⚠ P/O but is unverified.
Single-key commands found: D default fill/stroke, X toggle fill/stroke, `/` none, `,` last color, `.` last gradient, F screen mode, Shift+D draw mode, Shift+F presentation mode, Shift+X swap fill/stroke, Tab hide panels, Shift+Tab hide panels except tools, F1 help, F8, F12.
| Key | Action |
|---|---|
| `Cmd+W` | Close (`file.close`) |
| `Cmd+Alt+Shift+U` | Switch Units (`document.switchUnits`) |
| `Cmd+Alt+R` | Change to Global Rulers (`view.globalRulers`) |
| `Cmd+Z` | Undo (`edit.undo`) |
| `Cmd+Shift+Z` | Redo (`edit.redo`) |
| `Cmd+X` | Cut (`edit.cut`) |
| `Cmd+C` | Copy (`edit.copy`) |
| `Cmd+V` | Paste (`edit.paste`) |
| `Cmd+F` | Paste in Front (`edit.pasteInFront`) |
| `Cmd+B` | Paste in Back (`edit.pasteInBack`) |
| `Cmd+Shift+V` | Paste in Place (`edit.pasteInPlace`) |
| `Cmd+Alt+Shift+V` | Paste on All Artboards (`edit.pasteOnAllArtboards`) |
| `Delete` | Clear (`edit.clear`) |
| `Cmd+Shift+S` | Save As… (`file.saveAs`) |
| `Cmd+Alt+S` | Save a Copy… (`file.saveCopy`) |
| `Cmd+Shift+N` | New from Template… (`file.newFromTemplate`) |
| `F12` | Revert (`file.revert`) |
| `Shift+D` | Drawing Mode (`view.drawMode`) |
| `Cmd+Shift+M` | Move… (`object.move`) |
| `Cmd+D` | Transform Again (`object.transformAgain`) |
| `Cmd+Shift+]` | Bring to Front (`object.arrange.bringToFront`) |
| `Cmd+]` | Bring Forward (`object.arrange.bringForward`) |
| `Cmd+[` | Send Backward (`object.arrange.sendBackward`) |
| `Cmd+Shift+[` | Send to Back (`object.arrange.sendToBack`) |
| `Cmd+G` | Group (`object.group`) |
| `Cmd+Shift+G` | Ungroup (`object.ungroup`) |
| `Cmd+2` | Selection (`object.lock`) |
| `Cmd+Alt+2` | Unlock All (`object.unlockAll`) |
| `Cmd+3` | Selection (`object.hide`) |
| `Cmd+Alt+3` | Show All (`object.showAll`) |
| `Cmd+8` | Make (`object.compoundPath.make`) |
| `Cmd+Alt+Shift+8` | Release (`object.compoundPath.release`) |
| `Cmd+7` | Make (`object.clippingMask.make`) |
| `Cmd+Alt+7` | Release (`object.clippingMask.release`) |
| `Cmd+J` | Join (`path.join`) |
| `Cmd+Alt+J` | Average… (`path.average`) |
| `Cmd+Alt+Shift+J` | Average & Join… (`path.averageJoin`) |
| `Cmd+A` | All (`select.all`) |
| `Cmd+Alt+A` | All on Active Artboard (`select.allOnArtboard`) |
| `Cmd+Shift+A` | Deselect (`select.none`) |
| `Cmd+6` | Reselect (`select.reselect`) |
| `Cmd+Alt+]` | Next Object Above (`select.nextAbove`) |
| `Cmd+Alt+[` | Next Object Below (`select.nextBelow`) |
| `Shift+X` | Swap Fill and Stroke (`paint.swap`) |
| `D` | Default Fill and Stroke (`paint.default`) |
| `X` | Toggle Fill/Stroke Focus (`paint.toggleActive`) |
| `/` | None (`paint.none`) |
| `Cmd+Alt+.` | Stroke Weight Up (`stroke.weightUp`) |
| `Cmd+Alt+,` | Stroke Weight Down (`stroke.weightDown`) |
| `Cmd+/` | Add New Fill (`appearance.addFill`) |
| `Cmd+Alt+/` | Add New Stroke (`appearance.addStroke`) |
| `Cmd+L` | New Layer… (`layer.new`) |
| `Cmd+Shift+O` | Create Outlines (`type.createOutlines`) |
| `Cmd+Alt+Shift+2` | Unselected Artwork (`object.lock.unselected`) |
| `Cmd+Alt+Shift+3` | Unselected Artwork (`object.hide.unselected`) |
| `Cmd+Alt+Shift+D` | Transform Each… (`object.transformEach`) |
| `Cmd+Alt+B` | Make (`object.blend.make`) |
| `Cmd+Alt+Shift+B` | Release (`object.blend.release`) |
| `Cmd+Alt+Shift+W` | Make with Warp… (`object.envelope.makeWithWarp`) |
| `Cmd+Alt+M` | Make with Mesh… (`object.envelope.makeWithMesh`) |
| `Cmd+Alt+C` | Make with Top Object (`object.envelope.makeWithTopObject`) |
| `Cmd+Shift+K` | Color Settings… (`edit.colorSettings`) |
| `Cmd+Alt+Shift+Y` | Overprint Preview (`view.overprintPreview`) |
| `Cmd+Alt+V` | Paste without Formatting (`edit.pasteWithoutFormatting`) |
| `Cmd+Shift+.` | Increase Font Size (`type.size.increase`) |
| `Cmd+Shift+,` | Decrease Font Size (`type.size.decrease`) |
| `Cmd+Alt+Shift+.` | Increase Font Size by Five Steps (`type.size.increaseByFive`) |
| `Cmd+Alt+Shift+,` | Decrease Font Size by Five Steps (`type.size.decreaseByFive`) |
| `Cmd+Alt+Q` | Reset Tracking and Kerning (`type.resetTracking`) |
| `Cmd+Shift+X` | Reset Horizontal Scale (`type.resetHorizontalScale`) |
| `Cmd+Shift+D` | Show Transparency Grid (`view.transparencyGrid`) |
| `Cmd+5` | Make Guides (`view.guides.make`) |
| `Cmd+Alt+5` | Release Guides (`view.guides.release`) |
| `Cmd+Alt+;` | Lock Guides (`view.guides.lock`) |
| `Cmd+Alt+W` | Close All (`file.closeAll`) |
| `Cmd+Alt+Shift+I` | File Info… (`file.info`) |
| `Cmd+Alt+X` | Make (`livePaint.make`) |
| `Cmd+Shift+F8` | Edit Pattern (`object.pattern.edit`) |
| `Cmd+Shift+I` | Show Perspective Grid (`perspective.grid.show`) |
| `,` | Apply Last Color (`paint.lastColor`) |
| `.` | Apply Last Gradient (`paint.lastGradient`) |
| `Cmd+Shift+P` | Place… (`file.place`) |
| `Cmd+P` | Print (`file.print`) |
| `Cmd+Alt+P` | Document Setup… (`file.documentSetup`) |
| `Cmd+N` | New… (`file.newDialog`) |
| `Cmd+Alt+N` | New Without Dialog (`file.newWithoutDialog`) |
| `Cmd+K` | Preferences… (`edit.preferences`) |
| `Cmd+Alt+Shift+K` | Keyboard Shortcuts… (`edit.keyboardShortcuts`) |
| `Cmd+I` | Check Spelling… (`ui.checkSpelling`) |
| `Cmd+Y` | Outline (`view.outline`) |
| `Cmd+Alt+Y` | Pixel Preview (`view.pixelPreview`) |
| `Cmd+Shift+Y` | Hide Text Threads (`view.textThreads`) |
| `Cmd+Alt+G` | Hide Gradient Annotator (`view.gradientAnnotator`) |
| `Cmd+Alt+I` | Show Hidden Characters (`type.hiddenCharacters`) |
| `Cmd+Shift+L` | Align left (`type.alignLeft`) |
| `Cmd+Shift+C` | Align center (`type.alignCenter`) |
| `Cmd+Shift+R` | Align right (`type.alignRight`) |
| `Cmd+Shift+J` | Justify with last line aligned left (`type.justifyLeft`) |
| `Cmd+Shift+F` | Justify all lines (`type.justifyAll`) |
| `Cmd+Alt+Shift+F` | Highlight Font Name (`type.highlightFontName`) |
| `Cmd+Alt+K` | Highlight Kerning (`type.highlightKerning`) |
| `Cmd+Shift+U` | Underline (`type.underline`) |
| `Cmd+Shift+=` | Superscript (`type.superscript`) |
| `Cmd+Alt+Shift+=` | Subscript (`type.subscript`) |
| `Cmd+Alt+Shift+C` | Toggle Line Composer (`type.lineComposer`) |
| `Cmd+Alt+Shift+H` | Hyphenate (`type.hyphenate`) |
| `Cmd+Alt+Shift+E` | Last Effect… (`effect.last`) |
| `Cmd+=` | Zoom In (`view.zoomIn`) |
| `Cmd+-` | Zoom Out (`view.zoomOut`) |
| `Cmd+0` | Fit Artboard in Window (`view.fitArtboard`) |
| `Cmd+Alt+0` | Fit All in Window (`view.fitAll`) |
| `Cmd+1` | Actual Size (`view.actualSize`) |
| `Cmd+H` | Hide Edges (`view.edges`) |
| `Cmd+Shift+H` | Hide Artboards (`view.artboards`) |
| `Cmd+Shift+W` | Hide Template (`view.template`) |
| `Cmd+R` | Show Rulers (`view.rulers`) |
| `Cmd+Shift+B` | Hide Bounding Box (`view.boundingBox`) |
| `Cmd+;` | Hide Guides (`view.guides`) |
| `Cmd+U` | Smart Guides (`view.smartGuides`) |
| `Cmd+'` | Show Grid (`view.grid`) |
| `Cmd+Shift+'` | Snap to Grid (`view.snapToGrid`) |
| `Cmd+Alt+'` | Snap to Point (`view.snapToPoint`) |
| `Shift+F` | Presentation Mode (`view.presentation`) |
| `F` | Screen Mode (`view.screenMode`) |
| `Cmd+Shift+1` | Reset Rotate View (`view.rotateReset`) |
| `Tab` | Panels (`window.dock`) |
| `Shift+Tab` | Panels Except Tools and Control (`window.panels`) |
| `Cmd+F6` | Next Document (`window.nextDocument`) |
| `Cmd+Shift+F6` | Previous Document (`window.previousDocument`) |
| `Cmd+Shift+E` | Apply Last Effect (`effect.applyLast`) |
| `Cmd+4` | Repeat Pathfinder (`pathfinder.repeat`) |
| `Cmd+Shift+/` | Search Commands… (`help.commandPalette`) |
| `F1` | VectorCraft Help… (`help.discover`) |
| `Cmd+Q` | Quit VectorCraft (`app.quit`) |
| `F8` | Symbol Options… (`ui.symbolOptions`) |
| `Cmd+Alt+L` | New Layer Options… (`ui.newLayer`) |
| `Cmd+Alt+Shift+P` | Package… (`ui.packageDialog`) |
| `Cmd+Alt+Shift+S` | Save for Web (Legacy)… (`file.saveForWeb`) |
| `Cmd+F12` | Other Script… (`ui.runScript`) |

### SolidCraft
Source: `solidcraft-cli commands` (registry, 66 shortcuts). Highest-reliability list. Single keys act as tool hotkeys (context: sketch vs. solid, so M appears twice).
⚠ P/O: `P` = Project (sketch.project) and `O` = Offset (sketch.offset) while in a sketch; pressing P then O runs Project then Offset. `Ctrl+P` = Print Drawing, `Ctrl+Alt+O` Open View in New Window, `Ctrl+O` Open.
| Key | Action |
|---|---|
| `L` | Line (`sketch.line`) |
| `R` | 2-Point Rectangle (`sketch.rectangle.two_point`) |
| `C` | Center Diameter Circle (`sketch.circle.center`) |
| `D` | Sketch Dimension (`sketch.dimension`) |
| `X` | Normal/Construction (`sketch.construction`) |
| `W` | 3D Brush (`sketch.brush_3d`) |
| `Shift+W` | Erase Stroke (`sketch.erase_ink`) |
| `O` | Offset (`sketch.offset`) ⚠ P/O |
| `T` | Trim (`sketch.trim`) |
| `G` | Transform (`sketch.transform`) |
| `M` | Move/Copy Sketch Entities (`sketch.move`) |
| `P` | Project (`sketch.project`) ⚠ P/O |
| `E` | Extrude (`solid.extrude`) |
| `F` | Fillet (`solid.fillet`) |
| `H` | Hole (`solid.hole`) |
| `Q` | Press Pull (`solid.press_pull`) |
| `M` | Move/Copy (`solid.move`) |
| `J` | Joint (`joint.create`) |
| `Down` | Resize Panel Sash Down (`panel.sash.down`) |
| `Left` | Resize Panel Sash Left (`panel.sash.left`) |
| `Right` | Resize Panel Sash Right (`panel.sash.right`) |
| `Up` | Resize Panel Sash Up (`panel.sash.up`) |
| `Ctrl+I` | Isolate (`browser.isolate`) |
| `Ctrl+Shift+I` | Exit Isolation (`browser.unisolate`) |
| `Alt+Shift+E` | Expand All (`browser.expand_all`) |
| `Alt+Shift+C` | Collapse All (`browser.collapse_all`) |
| `Ctrl+Shift+A` | Toggle Assistant (`ui.assistant`) |
| `S` | Search Commands (`ui.palette`) |
| `V` | Show/Hide Selection (`ui.toggle_visibility`) |
| `Ctrl+Z` | Undo (`edit.undo`) |
| `Ctrl+Y` | Redo (`edit.redo`) |
| `Shift+R` | Repeat Last Command (`edit.repeat`) |
| `Delete` | Delete (`timeline.delete`) |
| `Ctrl+A` | Select All (`select.all`) |
| `Ctrl+N` | New Design (`file.new`) |
| `Ctrl+O` | Open (`doc.open`) |
| `Ctrl+S` | Save (`file.save`) |
| `Ctrl+Shift+S` | Save As (`file.save_as`) |
| `Ctrl+Alt+S` | Save All (`file.save_all`) |
| `Ctrl+B` | Print Face (`body.print_face`) |
| `I` | Measure (`inspect.measure`) |
| `A` | Appearance (`appearance.assign`) |
| `Ctrl+Alt+C` | Copy Look (`appearance.copy`) |
| `Ctrl+Alt+V` | Paste Look (`appearance.paste`) |
| `End` | Fit (`view.fit`) |
| `Home` | Home View (`view.home`) |
| `Ctrl+1` | Front View (`view.front`) |
| `Ctrl+2` | Back View (`view.back`) |
| `Ctrl+3` | Left View (`view.left`) |
| `Ctrl+4` | Right View (`view.right`) |
| `Ctrl+5` | Top View (`view.top`) |
| `Ctrl+6` | Bottom View (`view.bottom`) |
| `Ctrl+7` | Isometric View (`view.isometric`) |
| `Ctrl+Tab` | Next Tab (`view.next_tab`) |
| `Ctrl+Shift+Tab` | Previous Tab (`view.previous_tab`) |
| `Ctrl+T` | Open Another View (`tab.view.open`) |
| `Ctrl+Alt+O` | Open View in New Window (`tab.view.pop_out`) |
| `Ctrl+Alt+W` | Move View to Window (`tab.view.move_to_window`) |
| `F11` | Clean Window (Present) (`tab.window.clean`) |
| `Ctrl+Shift+T` | Reopen Closed View (`tab.view.reopen`) |
| `F2` | Rename View (`tab.view.rename`) |
| `Ctrl+P` | Print Drawing (`drawing.print`) |
| `R` | Render Image (`render.start`) |
| `Escape` | Close Render Image (`render.result.close`) |
| `B` | Paint Appearance (`appearance.paint`) |
| `I` | Pick Up Appearance (`appearance.pick_up`) |

## Dux apps, players, Spotify, Bitwarden, Proton VPN

P/O summary:
- rmpc: `p` = TogglePause (global); `o` is a prefix: `oo` outputs, `op` (o then p) decoders, `oI`/`oi` info, `od` downloads, `oP` partitions. ⚠ P/O
- cliamp: `p` = Playlist manager, `o` = file browser, Shift+`O` = Podcasts provider, Shift+`P` = Plex provider. ⚠ P/O
- Quiver Launcher: `O` = Options (opens the focused item's menu). ⚠ P/O
- Dux Files: P/O are not bound while "Vim keys" is off (your setting: off). They jump to a name (type-ahead). With Vim keys on, `p` = paste. ⚠ P/O (conditional)
- Dux Calendar, Dux Player, Spotify, Bitwarden, Proton VPN: nothing on P or O alone. Bitwarden: Ctrl+P = copy password (menu accelerator).

### Dux Files (dfiles)
Source: command table embedded in `/usr/bin/dfiles` (QML `Shortcuts` singleton, read via strings/binary scan; same table feeds the F1 / ? overlay). User config `~/.config/dfiles/ui-settings.json`: `vimKeys: false`, `listTyping: "jump"`, no keymap overrides (keys are fixed in the table).
Reliability: high (from the app's own table).
Single keys with no modifier (vim keys OFF, current setting): letters A-Z = type-ahead (jump to a name or filter the folder); `/` = search; `?` = shortcuts; `Space` = preview; `Backspace` = parent folder; `Del` = trash; `Esc` = clear selection; F1 F2 F3 F4 F5 F6 F9 (below). With "Vim keys" ON (Settings toggle, off for you) letters become commands instead: `h j k l` move/open, `gg`/`G`, `gh` home, `H`/`L` back/forward, `t` new tab, `gt`/`gT` next/prev tab, `s` focus sidebar, `.` show hidden, `v` toggle item, `J`/`K` extend selection, `y` copy, `x` cut, `p` paste ⚠ P/O, `r` rename, `d` trash, `D` delete permanently, `u` undo. `o` is not bound in either mode.

| Key | Action |
|---|---|
| Return / Enter | Open |
| Shift+Return | Open in new tab |
| Ctrl+Shift+Return | Open in other pane |
| Ctrl+Return | Open containing folder |
| Ctrl+Shift+O | Open with... |
| Ctrl+Alt+T | Open terminal here |
| Arrows | Move cursor |
| Home / End / PgUp / PgDn | Jump to start / end / page |
| A-Z | Type-ahead jump (or filter) |
| Alt+Up, Backspace | Parent folder |
| Alt+Home | Home folder |
| Alt+Left / Alt+Right | Back / Forward |
| Ctrl+D | Bookmark |
| Ctrl+L | Type a location |
| Ctrl+Shift+K | Jump to a visited folder |
| Ctrl+F, / | Search in Files |
| Ctrl+Shift+F | Search home folder |
| Alt+F | Move to search filters |
| Ctrl+N | New window |
| Ctrl+T | New tab |
| Ctrl+W | Close tab |
| Ctrl+Shift+T | Reopen closed tab |
| Ctrl+Tab, Ctrl+PgDn | Next tab |
| Ctrl+Shift+Tab, Ctrl+PgUp | Previous tab |
| Alt+1..9 | Go to tab N |
| Ctrl+Shift+PgUp / PgDn | Move tab left / right |
| F3 | Split view |
| F6 | Switch pane |
| F9 | Toggle sidebar |
| Ctrl+B | Focus sidebar |
| Ctrl+1 / 2 / 3 | List / Grid / Column view |
| Ctrl++ / Ctrl+= , Ctrl+- , Ctrl+0 | Larger / smaller / default icons |
| Ctrl+Wheel | Resize icons |
| Ctrl+Shift+S | Sort by next column |
| Ctrl+Shift+R | Reverse sort order |
| Ctrl+H | Show hidden files |
| Space | Preview |
| F4 | Open preview in large view |
| Shift+Space, Ctrl+Shift+Space | Preview next / previous selection |
| Alt+PgUp / Alt+PgDn | Scroll preview |
| Ctrl+Alt+Left / Right / 0 | Resize preview / reset |
| F5, Ctrl+R | Reload |
| F1, ? | Shortcuts overlay |
| Ctrl+, | Settings |
| Ctrl+A | Select all |
| Ctrl+Shift+A | Invert selection |
| Ctrl+Space | Toggle item under cursor |
| Shift+Click / Shift+Arrows | Select range |
| Ctrl+Click | Toggle one item |
| Esc | Clear selection |
| Ctrl+C / Ctrl+X / Ctrl+V | Copy / Cut / Paste |
| Ctrl+Shift+V | Paste as link |
| F2 | Rename |
| Del | Trash |
| Shift+Del | Delete permanently |
| Ctrl+Z | Undo |
| Ctrl+Shift+Z, Ctrl+Y | Redo |
| Ctrl+Shift+D | Duplicate |
| Ctrl+Shift+N | New folder |
| Ctrl+Alt+N | New folder with selection |
| Ctrl+Shift+C | Copy path |
| Ctrl+I, Alt+Return | Properties |
| Menu, Shift+F10 | Context menu |
| Sidebar focused: Up/Down (j/k vim), Return/Space open, Del remove bookmark/eject, F2 rename, Menu menu, Esc back to files | Sidebar |

### Dux Calendar (dcal)
Source: shortcuts overlay table embedded in `/usr/bin/dcal` (QML, read from the binary). No user config dir for dcal. Reliability: high.
Single keys with no modifier: t h l j k g d w m a s r c / ? [ ] { } Tab Enter Esc Del. None on P or O.

| Key | Action |
|---|---|
| t | Go to today |
| h / Left | Previous day |
| l / Right | Next day |
| j / Down | Next event (next week in month view) |
| k / Up | Previous event (previous week in month view) |
| [ , PgUp | Previous day/week/month |
| ] , PgDn | Next day/week/month |
| { / } | Previous / next year |
| g | Go to date |
| Tab / Shift+Tab | Next / previous day with events |
| Shift+Arrows | Select days for new event (month view) |
| Enter | Open or create event |
| Esc | Clear event selection |
| d, Ctrl+1 | Day view |
| w, Ctrl+2 | Week view |
| m, Ctrl+3 | Month view |
| a, Ctrl+4 | Agenda view |
| Ctrl+5 | Tasks view |
| s | Focus or leave sidebar |
| (sidebar) j / k | Move through items |
| (sidebar) h / l | Collapse / expand section |
| (sidebar) Enter, Space | Toggle calendar, switch view, sync account |
| (sidebar) Del | Remove calendar or account |
| (sidebar) r | Rename calendar |
| (sidebar) Esc | Back to calendar |
| Ctrl+C / Ctrl+X / Ctrl+V | Copy / cut / paste events |
| Ctrl+D | Duplicate selected events |
| Ctrl+Shift+D | Duplicate to next day |
| Ctrl+A | Select all events on the day |
| Ctrl+Click / Shift+Click | Add to selection / range |
| Menu | Event actions |
| Del, Backspace | Delete selected events |
| c, Ctrl+N | Create event |
| / , Ctrl+F | Search |
| Ctrl+, | Settings |
| ? | Toggle this help |

### Dux Player (dplayer)
Source: `~/Projects/dux-player/README.md` "Keyboard" section (keys "fixed") and `quickshell/Modules/MainWindow.qml`, `Common/UiConfig.qml`, `MediaSeekbar.qml`, `LyricsView.qml`, `QueueList.qml`. User config `~/.config/dplayer/ui-settings.json`: `shortcuts: {}` (no overrides; only the two search shortcuts are rebindable). Reliability: high (source). Installed binary is built from this repo.
Single keys with no modifier: Space, Left, Right, `F`, Esc, Del/Backspace (queue). None on P or O.
Also: Space/arrows/F are ignored while typing in a text field, and Space/Left/Right stay with a focused control reached by Tab.

| Key | Action |
|---|---|
| Space | Play / pause |
| Ctrl+Space | Play / pause (works even from a text field) |
| Left / Right | Seek -5 s / +5 s |
| Ctrl+Left / Ctrl+Right | Previous / next track |
| F | Open or close full Now Playing view |
| Esc | Close the last-opened dialog/view/layer |
| Alt+Left / Alt+Right (Back / Forward keys, mouse side buttons) | Page back / forward |
| Ctrl+F (rebindable "searchPage") | Focus this page's search |
| Ctrl+Shift+F (rebindable "searchAll") | Search everything |
| Ctrl+, / Preferences key | Settings |
| Ctrl+A | Select all (track list, queue, search) |
| Seekbar focused: Left/Right = -/+5 s, PgUp/PgDn = +/-10%, Home/End = start/end | Seekbar |
| Lyrics view: Up/Down scroll, PgUp/PgDn page | Lyrics |
| Queue: Del / Backspace remove entry, Menu = context menu | Queue |
| Menu key, Shift+F10 | Context menu on rows/bars |
CLI for global keybinds: `dplayer play|next|...` (README).

### Quiver Launcher (quiver-launcher)
Source: no help files in the package (`/opt/quiver-launcher/QuiverLauncher.AppImage`, Tauri; contents not extracted since that needs running it). Defaults read from the official source on GitHub, `QuiverLauncher/quiver-launcher` `apps/launcher/src/spatial.ts` (`DEFAULT_KEYS`). Your `~/.local/share/com.quiverlauncher.app/settings.json` has no key overrides, so defaults apply. (Version in that source may differ slightly from installed 4.0.0.) Reliability: medium-high.
Single keys with no modifier: `O`, `G`, Enter, Esc, Home, arrows, PgUp, PgDn.  ⚠ P/O: `O` = Options.

| Key | Action |
|---|---|
| Enter | Confirm / select |
| Esc, Alt+Left, mouse back | Cancel / back |
| Alt+Right, mouse forward | Forward |
| O | Options (opens focused item's menu) ⚠ P/O |
| G | Quick action (main button of focused card/page, e.g. Get or Play) |
| Home | Back to top |
| Arrow keys | Navigate |
| PgUp / PgDn | Scroll up / down |
| Ctrl+PgUp / Ctrl+PgDn | Previous / next tab |
| Ctrl+Up / Ctrl+Down | Previous / next letter or page in library |
| Menu key | Context menu on focused item |
| Esc in dialogs | Close |
Bindings are remappable in Settings. Text fields keep their own keys. Gamepad bindings also exist.

### cliamp (~/.local/bin/cliamp v1.63.2)
Source: official docs `https://raw.githubusercontent.com/bjarneo/cliamp/main/docs/keybindings.md` (main branch; installed binary is v1.63.2, some keys may differ). In-app: `?` or Ctrl+K. `--help` has no keymap. No config.toml present (~/.config/cliamp only has log/socket), so defaults apply. Reliability: medium-high.
Single keys with no modifier are used heavily. ⚠ P/O: `p` = Playlist manager, `o` = file browser, `O` = Podcasts provider, `P` = Plex provider.

| Key | Action |
|---|---|
| Space | Play / pause |
| s | Stop |
| > or . | Next track |
| < or , | Previous track |
| Left / Right | Seek -/+5 s |
| Shift+Left/Right | Seek -/+30 s |
| N then j | Seek to N*10 % |
| + / - | Volume up / down |
| ] / [ | Speed +/-0.25x (lyrics: timing offset) |
| m | Mono |
| Ctrl+J | Jump to time |
| Tab / Shift+Tab | Cycle controls |
| j k / Up Down | Move cursor |
| PgUp/PgDn, Ctrl+U/Ctrl+D | Page |
| Home End / g G | Top / bottom |
| Shift+Up/Down | Move track in playlist |
| Ctrl+O | Reverse playlist order |
| h l | Adjust focused setting |
| Enter | Play selected |
| / | Filter playlist |
| Ctrl+X | Expand/collapse playlist |
| Ctrl+Z | Undo playlist change |
| o | Open file browser ⚠ P/O |
| b, Esc | Back to provider |
| e / Alt+E | EQ preset next / previous |
| t | Theme picker |
| v / Ctrl+V / V | Visualizer cycle / pick / fullscreen |
| Ctrl+H | Toggle album headers |
| Ctrl+G | Toggle hint bar |
| Ctrl+B | Toggle settings pane |
| f | Toggle favourite |
| * then 0-5 | Rate (Navidrome) |
| Ctrl+F | Search in provider (or YouTube) |
| u | Load URL |
| d | Audio device picker |
| y | Lyrics; r retries lookup |
| i | Item info |
| Ctrl+I | Metadata panel |
| Ctrl+S | Save track to downloads |
| w | Write track to local playlist |
| N | Provider browser |
| L / R / O / S / P / J / E / Y / C / X / M / Q / T / I / K / U / B | Open provider: Local / Radio / Podcasts ⚠ / Spotify / Plex ⚠ / Jellyfin / Emby / YouTube / SoundCloud / Mixcloud / NetEase / Qobuz / Tidal / iBroadcast / Bandcamp / Telegram / Audiobookshelf |
| a / A | Queue toggle / queue manager (c clear, x remove, d device) |
| F | Subscribed shows overlay |
| x | Remove highlighted track |
| p | Playlist manager ⚠ P/O (in it: `p` plays all from top / add to start in the save picker) |
| r | Cycle repeat |
| z | Toggle shuffle |
| q (in pickers/overlays) | Close |
| Ctrl+K, ? | Keymap |
Remote control (not keys): `cliamp toggle|next|prev|status`.

### rmpc (0.11.0)
Source: built-in default config printed by `rmpc config` (keybinds block); docs in `/usr/share/doc/rmpc/README.md`. No `~/.config/rmpc`, so these defaults apply. Key sequences (e.g. `oo`) are typed one after another. Reliability: high for these defaults (pane-specific binds, e.g. Directories/Artists/Playlists panes, are in the config's per-pane blocks and add more; not enumerated here).
⚠ P/O: `p` = TogglePause; `o` starts sequences: `oo` Outputs, `op` Decoders, `oI` current song info, `oi` info of selected item, `od` Downloads, `oP` Partition.

| Key | Action |
|---|---|
| q | Quit |
| ? | Help |
| : | Command mode |
| oI | Current song info ⚠ P/O |
| oo | Show outputs ⚠ P/O |
| op | Show decoders ⚠ P/O |
| od | Show downloads |
| oP | Partition |
| z / x / c / v | Toggle repeat / random / consume / single |
| p | Toggle pause ⚠ P/O |
| s | Stop |
| > / < | Next / previous track |
| f / b | Seek forward / back |
| . / , | Volume up / down |
| Tab, gt / Shift+Tab, gT | Next / previous tab |
| 1-7 | Tabs Queue, Directories, Artists, Album Artists, Albums, Playlists, Search |
| Ctrl+u / Ctrl+U | Update / Rescan database |
| R | Add random |
| Ctrl+c, Esc | Close |
| Enter | Confirm |
| k j h l / arrows | Up Down Left Right |
| Ctrl+w k/j/h/l, Ctrl+arrows | Move between panes |
| K / J | Move item up / down |
| Ctrl+u / Ctrl+d | Half page up / down |
| Ctrl+b, PgUp / Ctrl+f, PgDn | Page up / down |
| gg / G | Top / bottom |
| Space | Select |
| Ctrl+Space | Invert selection |
| / | Search |
| n / N | Next / previous result |
| a / A | Add / add all |
| D | Delete (from playlist / dir) |
| Ctrl+r | Rename |
| i | Focus input |
| oi | Show info of item ⚠ P/O |
| Ctrl+z | Context menu |
| Ctrl+s s / Ctrl+s a | Save queue (selected / all) |
| r | Rate |
| Queue pane: d delete, D delete all, Enter play, C jump to current, X shuffle | Queue |

### Spotify (flatpak com.spotify.Client)
Source: official Spotify support page `https://support.spotify.com/us/article/keyboard-shortcuts/` (fetched). The flatpak has no shortcut file (`~/.var/app/com.spotify.Client/config` has no keymap). The page lists the Windows/Mac set; the Linux desktop client uses the Windows (Ctrl) variants (from memory, unverified). The page is partial ("including, but not limited to"); in-app Ctrl+/ shows the full list. Reliability: medium.
Single keys with no modifier: Space (play/pause), M (mute), arrow keys in lists. No P or O.

| Key | Action |
|---|---|
| Space | Play / pause |
| M | Mute / unmute |
| Ctrl+K | Open search |
| Ctrl+L | Go to search (Windows/Linux) |
| Ctrl+/ or Ctrl+? | Help (shortcut list) |
| Alt+Shift+B | Like / dislike song |
| Alt+Shift+F6 | Log out |
| Ctrl+A | Select all |
| Ctrl+F | Filter |
| Ctrl+S | Shuffle (Windows/Linux) |
| Ctrl+R | Repeat (Windows/Linux) |
| Alt+Shift+0 / 1 / 2 / 3 / 4 / 5 | Library / Playlists / Podcasts / Artists / Albums / Audiobooks |
| Alt+Shift+H | Home |
| Ctrl+, | Preferences |
| Alt+Shift+J | Now Playing |
| Alt+Shift+S | Liked Songs |
| Alt+Shift+M | Made For You |
| Alt+Shift+N | New Releases |
| Alt+Shift+C | Charts |
| Alt+Shift+Q | Queue |
| Alt+J | Open context menu |
| Alt+Shift+R | Toggle Now Playing sidebar |
| Alt+Shift+L | Toggle Your Library sidebar |
| Up / Down arrow | Previous / next (as the page lists it; list navigation) |
| Left / Right arrow | Add to library / add to queue (as the page lists it) |
| Ctrl+Left / Ctrl+Right, Ctrl+Up / Ctrl+Down | Previous/next track, volume (from memory, unverified; not on the fetched page) |

### Bitwarden desktop (bitwarden-desktop 2026.3.1)
Source: `/usr/lib/bitwarden/app.asar` `main.js` (menu accelerators, read by extracting a copy). Renderer (Angular) code has no extra global hotkeys beyond Enter/Esc/Tab handlers. Config `~/.config/Bitwarden` has no keymap. The Electron role items below carry Electron defaults (from memory, unverified). Reliability: high for the accelerators; medium for role defaults. No single-key shortcuts. Autotype global hotkey default: Ctrl+Alt+B (setting, may be off). Ctrl+P = copy password (not O/P letter alone).

| Key | Action |
|---|---|
| Ctrl+N | Add new login |
| Ctrl+Shift+L / C / I / S / K | New: login (item type menu) / card / identity / secure note / SSH key |
| Ctrl+F | Search vault |
| Ctrl+G | Generator |
| Ctrl+= / Ctrl+- / Ctrl+0 | Zoom in / out / reset |
| Ctrl+, | Settings |
| Ctrl+L | Lock all vaults |
| Ctrl+U | Copy username |
| Ctrl+P | Copy password |
| Ctrl+T | Copy verification code (TOTP) |
| Ctrl+Shift+M | Hide to tray |
| Ctrl+Shift+T | Always on top |
| Ctrl+Z / Ctrl+Shift+Z / Ctrl+X / Ctrl+C / Ctrl+V / Ctrl+A | Edit roles |
| F11 | Toggle fullscreen (Electron role, from memory) |
| Ctrl+Shift+R | Force reload (Electron role, from memory) |
| Ctrl+Shift+I | Toggle dev tools (Electron role, from memory; clashes in name with New identity item) |
| Ctrl+M / Ctrl+W / Ctrl+Q | Minimize / close / quit (Electron roles, from memory) |
| Ctrl+Alt+B | Autotype global shortcut (default; Bitwarden setting) |

### Proton VPN (protonvpn-app 4.20.0, GTK4 Python)
Source: package `proton-vpn-gtk-app` files under `/usr/lib/python3.14/site-packages/proton/vpn/app/gtk` (`widgets/main/main_window.py` `add_keyboard_shortcut`, `widgets/vpn/vpn_widget.py`; grep for accelerators/key controllers across all .py/.ui). Reliability: high that this is the only app-defined shortcut; GTK default widget keys (Tab, Enter, Esc in dialogs, Ctrl+A/C/V in entries) also apply (from memory).
No single-key shortcuts, no P or O.

| Key | Action |
|---|---|
| Ctrl+F | Focus the server search box |

## Desktop apps

Legend: "⚠ P/O" = binding on P or O (alone, as a chord, or as P-then-O sequence).

### Files (Nautilus 51.2)
Source: /usr/bin/nautilus embedded shortcuts-dialog.ui (read with `strings`). No user overrides.
Important: typing any letter/digit with no modifier starts type-ahead search in the current folder (so P or O alone just starts a search). `/` opens location bar at root, `~` at home.

| Key | Action |
|---|---|
| Ctrl+O or Enter | Open |
| Ctrl+Enter | Open in new tab |
| Shift+Enter | Open in new window |
| Alt+Ctrl+O | Open item location (search/recent only) ⚠ P/O |
| Alt+Down | Open with default app / go down |
| Ctrl+. | Open current dir in console |
| Shift+F10 | Context menu |
| Ctrl+Shift+N | New folder |
| Ctrl+X / Ctrl+C / Ctrl+V | Cut / copy / paste |
| F2 | Rename |
| Delete / Shift+Delete | Trash / delete permanently |
| Ctrl+M / Ctrl+Shift+M | Create link to copied / selected item |
| Ctrl+I or Alt+Enter | Properties |
| Ctrl+D | Bookmark location |
| Ctrl++ / Ctrl+- / Ctrl+0 | Zoom in / out / reset |
| Ctrl+1 / Ctrl+2 | List view / grid view |
| F5 or Ctrl+R | Refresh |
| Ctrl+H | Show/hide hidden files |
| F9 (win.toggle-sidebar, key not in dialog; from memory, unverified) | Toggle sidebar |
| Ctrl+A / Shift+Ctrl+I / Ctrl+S | Select all / invert / select matching |
| Alt+Left / Alt+Right | Back / forward |
| Alt+Up / Alt+Down / Alt+Home | Parent / child / home |
| Ctrl+L | Enter location |
| / and ~ | Location bar with / or ~ |
| Ctrl+F / Ctrl+Shift+F | Search current folder / search everywhere |
| Ctrl+T (action win.new-tab, key from memory, unverified) / Ctrl+N | New tab / new window |
| Ctrl+W | Close tab/window |
| Ctrl+PgUp / Ctrl+PgDn | Prev / next tab |
| Alt+1..9 | Go to tab (dialog says "Alt+0...8") |
| Ctrl+Shift+T | Restore closed tab (from memory) |
| Ctrl+, | Preferences |
| Ctrl+? | Shortcuts window |
| F1 | Help |
| Ctrl+Q | Quit |
| Left/Right arrows | Expand/collapse folder (tree/list) |

### Thunderbird 161.0
Source: /usr/lib/thunderbird/omni.ja, messenger.xhtml `mailKeys` keyset + menubar.ftl/messenger.ftl (key letters). No user overrides read. Single-key shortcuts act in the message list/folder pane (not while typing in a text field). Compose-window keys below the table are from memory.

| Key | Action |
|---|---|
| Ctrl+N or Ctrl+M | New message |
| R | Mark thread as read |
| Ctrl+R / Ctrl+Shift+R | Reply / reply all |
| Ctrl+Shift+L | Reply to list |
| Ctrl+L | Forward |
| Ctrl+E | Edit as new |
| Ctrl+O | Open message in new window ⚠ P/O |
| Ctrl+Shift+O | Open conversation ⚠ P/O |
| Ctrl+P | Print ⚠ P/O |
| **P** | **Go to previous unread message** ⚠ P/O |
| N | Next unread message |
| F | Next message |
| B | Previous message |
| T | Next unread thread |
| M | Toggle read/unread |
| S | Toggle star (flag) (key listed as "S", Shift variant in source) |
| J / Shift+J | Mark as junk / not junk |
| A | Archive |
| C / Shift+C | Mark all read by date / mark all read |
| Ctrl+Shift+A | Select thread |
| W / K / Shift+K | Watch thread / ignore thread / ignore subthread |
| Ctrl+Shift+M | Move to folder again |
| Delete / Shift+Delete | Delete / delete permanently |
| F2 | Rename folder |
| * / \ | Expand / collapse all threads |
| [ / ] | Go back / forward in message history |
| Alt+Home | Start page |
| F5 / F9 | Get new messages |
| Shift+F5 / Shift+F9 | Get messages for all accounts |
| Ctrl+K | Focus quick search |
| Ctrl+F / Ctrl+G / Ctrl+Shift+G / F3 / Shift+F3 | Find in message / next / previous |
| F8 | Toggle message pane |
| F6 / Ctrl+F6 / Shift+F6 / Ctrl+Tab | Switch pane focus |
| Ctrl++ / Ctrl+- / Ctrl+0 | Zoom |
| Ctrl+U | View source |
| Ctrl+Shift+T | Reopen closed tab |
| Ctrl+W / Ctrl+F4 | Close tab/window |
| Ctrl+Q | Quit |
| Compose (from memory, unverified): Ctrl+Enter send, Ctrl+Shift+Enter send later, Ctrl+K? no: Ctrl+Shift+K / Ctrl+Shift+E attach/address are unverified | |

### Bambu Studio 2.9.2.65 (flatpak)
Source: upstream src/slic3r/GUI/KBShortcutsDialog.cpp (github bambulab/BambuStudio master), cross-checked against strings in the installed binary (Shift+E, Shift+D, Gizmo FDM paint-on seam etc. present). Ctrl = Ctrl on Linux. No user overrides found in ~/.var/app/com.bambulab.BambuStudio/config.

| Key | Action |
|---|---|
| Ctrl+N | New project |
| Ctrl+O | Open project ⚠ P/O |
| Ctrl+S / Ctrl+Shift+S | Save / save as |
| Ctrl+I | Import STL/STEP/3MF/OBJ/AMF |
| Ctrl+G | Export plate sliced file |
| Ctrl+Shift+G | Print plate |
| Ctrl+R | Slice plate |
| Ctrl+X / C / V | Cut / copy / paste |
| Ctrl+P | Preferences ⚠ P/O |
| Ctrl+Shift+M | 3Dconnexion settings |
| Ctrl+Tab | Switch tab page |
| Delete | Delete selected |
| Shift+? | Show shortcuts list |
| A | Arrange all objects |
| Shift+A | Arrange objects on selected plates |
| Shift+R | Auto-orient |
| Shift+Tab | Collapse/expand sidebar |
| Z | Camera: fit to scene/selection |
| M | Gizmo move |
| S | Gizmo scale |
| R | Gizmo rotate |
| C | Gizmo cut |
| F | Gizmo place face on bed |
| L | Gizmo SLA support points (also: one-layer mode in Preview) |
| **P** | **Gizmo FDM paint-on seam** ⚠ P/O |
| Esc | Deselect all |
| 1-9 | Set filament for object/part |
| Arrow keys | Move selection 10 mm (Shift+arrow = 1 mm; Ctrl+arrow = camera-space move) |
| Ctrl+0..7 | Camera view: default, top, bottom, front, behind, left, right, isometric |
| Ctrl+W | Reset window layout |
| Ctrl+E / Shift+E | Show labels by layer / by object |
| Ctrl+L | Show overhang |
| Ctrl+A | Select all |
| Ctrl+Shift+D | Delete all |
| Ctrl+Z / Ctrl+Shift+Z or Ctrl+Y | Undo / redo |
| Ctrl+K | Clone selected (object list) |
| Space | Rename selected in object list |
| Alt+Left mouse | Select a part; Ctrl+Left = multi-select; Shift+Left drag = rectangle select |
| Preview: arrows move slider thumbs, L one-layer mode, Shift/Ctrl+arrow or wheel = 5x faster | |

### FreeCAD 26.3 (profile v1-1)
Source: upstream FreeCAD main source (src/Gui/Command*.cpp, src/Mod/*/ sAccel / "Accel") extracted with a script; label pairing in Mod entries is heuristic, key strings are exact. User overrides: ~/.config/FreeCAD/v1-1/user.cfg Shortcut group is empty (no overrides). Two-key entries are SEQUENCES: press first key, then the second (e.g. V then O).

General / View
| Key | Action |
|---|---|
| Ctrl+N / Ctrl+O / Ctrl+S / Ctrl+Shift+S | New / open / save / save as |
| Ctrl+Alt+Shift+S | Save a copy |
| Ctrl+Shift+I / Ctrl+E | Import / export |
| Ctrl+P | Print ⚠ P/O |
| Ctrl+Q | Exit |
| Ctrl+Z / Ctrl+Shift+Z or Ctrl+Y / Ctrl+X/C/V | Undo / redo / cut/copy/paste |
| Ctrl+A / Delete | Select all / delete |
| Ctrl+R (QKeySequence::Refresh) / Ctrl+Shift+R | Recompute |
| Alt+Enter | Properties |
| Ctrl+, | Preferences |
| F1 | Help; Shift+F1 What's this |
| Ctrl+F6 | Execute macro |
| Space | Toggle visibility of selection |
| 0 / 1 / 2 / 3 / 4 / 5 / 6 | View: isometric / front / top / right / rear / bottom / left |
| Home | Home view; End recall working view; Shift+End store working view |
| Shift+Left / Shift+Right | Rotate view left/right |
| V,F / V,S | Fit all / fit selection |
| **V,O** | **Orthographic view** ⚠ P/O |
| **V,P** | **Perspective view** ⚠ P/O |
| V,T | Toggle transparency |
| V,D / V,U | Docked / undocked |
| A,C | Toggle axis cross |
| Shift+F | Freeze display |
| F11 / Alt+F11 | Fullscreen |
| Esc | Toggle navigation/edit mode |
| Ctrl+B / Shift+B / Shift+E | Box zoom / box selection / box element selection |
| T,G | Go to selection |
| S,B / S,F | Selection back / forward |
| S,G / S,D | Go to linked object / deepest linked |
| G,G | Clarify selection |
| T,1..5 / T,D / T,T | Sync view/selection/placement, preselection, record selection, drag, bypass overlay |
| Ctrl+Left/Right/Up/Down | Toggle left/right/top/bottom panels; Ctrl+0 bottom panels |
| Ctrl+Shift+P | Send to Python console ⚠ P/O |
| Ctrl+Tab / Ctrl+F4 / Ctrl+W (close) | Next window / close |

Part: X,S vertex / E,S edge / F,S face selection filter, C,S clear filter.
Draft (sequences): L,I or P,L line; A,R arc; A,T arc 3pts; C,I circle; E,L ellipse; R,E rectangle; **P,G polygon** ⚠; B,Z bezier; B,S b-spline; D,I dimension; T,E text; H,A hatch; M,V move; R,O rotate; S,C scale; M,I mirror; O,S offset; C,L clone; D,N downgrade; U,P upgrade; J,O join; S,P split; T,R trim/extend; S,H stretch; G,R grid; W,P select plane; C,M or Shift+Space construction mode; Shift+S snap toggle; V,A shape 2D view; D,E edit.
Sketcher (sequences/single keys): G,L line; G,M polyline; G,A arc; G,C circle; G,R rectangle; G,V centered rectangle; G,O rounded rect ⚠(O); **G,P,n polygon (3-8)** ⚠; G,S slot; G,B,B b-spline; G,F,F fillet; G,T trim; G,Q extend; G,X external geometry; G,Y point; G,N toggle construction; Q,P align view; Q,S section view; Single keys: H horizontal, V vertical, **P parallel** ⚠, N perpendicular, T tangent, **O point-on-object** ⚠, E equal, S symmetric, R radius/diameter, D dimension, L horizontal dim, I vertical dim, A horiz/vert, W move/array; K,x constraint dims (K,D distance, K,R radius, K,**O** diameter ⚠, K,A angle, K,L lock, K,B block, K,S radius/diameter, K,X toggle reference, K,Z toggle constraints); Z,x edit ops (Z,M move, Z,C copy, Z,L clone, Z,S mirror, Z,A rectangular array, Z,T offset, Z,**P** rotate/polar ⚠, Z,P,S scale, **Z,O select origin** ⚠, Z,H/Z,V select axes, Z,K/E/F selections, Z,I internal geometry, Z,R remove axes alignment, Z,Z virtual space).
Assembly (single letters in assembly workbench, from Assembly source): A new assembly, **P new part** ⚠, **O bill of materials** ⚠, I insert component, F fixed joint, R revolute, C cylindrical, S slider, B ball, D distance, N parallel, M perpendicular, X angle, Q rack-pinion, W screw, T gears, L belt, G toggle grounded, Y rigid group, V simulation, E exploded view, Z solve.
CAM (sequences): P,J new job; P,I inspect toolpath; **P,P post process** ⚠; **P,O post process selected** ⚠; P,S sanity check; P,V quick validate; P,T add toolbit; P,L finish loop; P,X toggle operation; P,M / P,N (job/ops).
BIM (sequences, partial): W,A wall; W,N window; D,O door; S,B slab; R,F roof; S,R stairs; B,M beam; C,O column; **P,A panel, P,C panel cut, P,S panel sheet, P,I pipe, P,F profile** ⚠; L,V level; S,I site; B,U building; M,A material; V,I new view; V,D 2D drawing; T,P page; Alt+; ' [ ] , . nudge keys; Shift+Del move to trash; I,x IFC ops; W,P,1/2/3 working plane front/top/side; 9 working plane view; Ctrl+Space clone component.
Spreadsheet: Ctrl+B/I/U bold/italic/underline, Ctrl+Shift+A alias. TechDraw: D dimension, Shift+H / Shift+V horizontal/vertical length dim. Material: Ctrl+D. Surface: Ctrl+H.

### Bottles 67.11 (flatpak)
Source: installed /app/share/bottles/bottles/frontend/main.py (`__create_action` accelerators) + bottles.gresource help-overlay.ui. High reliability. (Help overlay shortcut window itself is win.show-help-overlay; GTK default Ctrl+? , from memory, unverified.)

| Key | Action |
|---|---|
| Ctrl+N | New bottle |
| Ctrl+I | Import bottle |
| Ctrl+J | Journal |
| Ctrl+, | Preferences |
| F1 | Documentation |
| Ctrl+Q or Ctrl+W | Quit |
No P/O single-key bindings.

### Nicotine+ (python3.14 pynicotine)
Source: /usr/lib/python3.14/site-packages/pynicotine/gtkgui/application.py and widgets (Accelerator(...) calls). No user keymap (config has none). Ctrl is replaced by Meta only on macOS.

| Key | Action |
|---|---|
| Ctrl+Shift+C / Ctrl+Shift+D | Connect / disconnect |
| Ctrl+Shift+A | Toggle away |
| Ctrl+Shift+W | Wishlist |
| Ctrl+Shift+R | Rescan shares |
| Ctrl+Q / Ctrl+Alt+Q | Quit / force quit |
| Ctrl+? or F1 | Keyboard shortcuts |
| **Ctrl+, or Ctrl+P** | **Preferences** ⚠ P/O |
| F10 / Shift+F10 | Main menu / context menu |
| F6 | Change focus view |
| Ctrl+L | Show log pane |
| Ctrl+Shift+T | Reopen closed tab |
| Ctrl+W or Ctrl+F4 | Close tab |
| Ctrl+Tab / Ctrl+Shift+Tab | Cycle tabs |
| Ctrl+1..9 or Alt+1..9 | Go to primary tab N |
| Ctrl+X/C/V, Ctrl+A | Cut/copy/paste/select all |
| Ctrl+. | Insert emoji |
| Ctrl+F / Ctrl+G / Ctrl+Shift+G (F3/Shift+F3) | Find / next / previous |
| Ctrl+R or F5 | Refresh |
| Ctrl+\ | Expand/collapse all rows |
| Ctrl+S | Save |
| Ctrl+Enter | Download to... |
| Alt+Enter | File properties |
| Ctrl+Shift+Enter, Shift+Enter, Ctrl+Alt+Enter | User browse: download/open actions (folder/file) |
| Delete | Remove selected |
| BackSpace | Back |
| **r** | Retry transfer (single key, in transfers list) |
| **t** | Abort transfer (single key, in transfers list) |
| Esc | Close dialog / hide search bar |
| Shift+Tab | Tab-complete previous (chat entry) |

### qBittorrent 5.3.1
Source: upstream release-5.3.1 src/gui/mainwindow.cpp, mainwindow.ui, transferlistwidget.cpp, rsswidget.cpp, searchwidget.cpp etc. (installed version matches). No shortcut overrides in ~/.config/qBittorrent/qBittorrent.conf.

| Key | Action |
|---|---|
| Ctrl+O | Add torrent file ⚠ P/O |
| Ctrl+Shift+O | Add torrent link (download from URL) ⚠ P/O |
| Ctrl+N | Create torrent |
| Ctrl+Q | Exit |
| **Alt+O** | **Options** ⚠ P/O |
| Ctrl+I | Statistics |
| Ctrl+S | Start selected |
| **Ctrl+P** | **Stop (pause) selected** ⚠ P/O |
| **Ctrl+Shift+P** | **Pause all (session)** ⚠ P/O |
| Ctrl+Shift+S | Resume all |
| Ctrl+Plus / Ctrl+Minus | Increase / decrease queue position |
| Ctrl+Shift+Plus / Ctrl+Shift+Minus | Top / bottom of queue |
| Ctrl+M | Minimize (in transfer list: Ctrl+M = force start) |
| Ctrl+L | Lock qBittorrent |
| Ctrl+R | Force recheck (transfer list) |
| Ctrl+F or Ctrl+E | Focus search/filter |
| Alt+1 / Alt+2 / Alt+3 / Alt+4 | Transfers / Search / RSS / Execution log tabs |
| F1 | Documentation |
| F2 | Rename |
| Delete / Shift+Delete | Remove torrent / remove with files |
| Enter | Open / details |
| Ctrl+C | Copy (peer list) |
No bare P or O.

### GParted 1.8.1
Source: upstream src/Win_GParted.cc (Gtk::AccelKey lines) + menu mnemonics (underlined letters). No config.

| Key | Action |
|---|---|
| Ctrl+R | Refresh devices |
| Ctrl+Z | Undo last operation |
| Ctrl+Enter | Apply all operations |
| Ctrl+Q | Quit |
| F1 | Help contents |
| Insert | New partition |
| Delete | Delete partition |
| Ctrl+C / Ctrl+V | Copy / paste partition (menu stock accelerators) |
| Alt+G / Alt+E / Alt+V / Alt+D / **Alt+P** / Alt+H | Menus GParted / Edit / View / Device / Partition ⚠ / Help (mnemonics) |
| Partition menu mnemonics (after opening it): N new, R resize/move, F format to, M mount, A/N name partition, L label ... (from source labels, `_N`ew, `_Resize/Move`, `_Format to`, `_Mount on`) | |

### Volume Control (pavucontrol 6.2)
Source: upstream pavucontrol master src/mainwindow.cc `on_key_press_event` + mainwindow.ui mnemonics (6.2 is the GTK4 version this code is from; not diffed against the installed binary).

| Key | Action |
|---|---|
| Ctrl+1 .. Ctrl+5 (or numpad) | Switch tab: Playback, Recording, Output Devices, Input Devices, Configuration |
| Ctrl+Q or Ctrl+W | Close |
| Alt+P / Alt+R / Alt+O / Alt+I / Alt+C | Tab mnemonics: Playback ⚠(P) / Recording / Output Devices ⚠(O) / Input Devices / Configuration |
No single-key bindings.

### Kid3 3.10.2
Source: /usr/share/doc/HTML/en/kid3/index.docbook (handbook). Only the 11 documented defaults; Kid3 has user-editable shortcuts (Settings > Configure Shortcuts) but ~/.config/kid3rc has no Shortcut section, so defaults apply. Other Qt standard shortcuts in menus may exist but are not documented.

| Key | Action |
|---|---|
| Ctrl+O | Open files ⚠ P/O |
| Ctrl+D | Open folder |
| F5 | Reload |
| Ctrl+S | Save |
| Ctrl+Q | Quit |
| Alt+A | Select all |
| Ctrl+Shift+A | Deselect |
| Alt+Up / Alt+Down | Previous / next file |
| Ctrl+F | Find |
| Ctrl+R | Replace |
| Alt+Left / Alt+Right | Previous / next section |
| Ctrl+Shift+V | Paste from other tag |
| Ctrl+C / Ctrl+V | Copy / paste tag (tag sections) |
| Shift+Delete / Delete / Insert / F2 | Remove / delete / add / edit frame (frame table) |

### PrimeHack 1.0.9 (Dolphin-based, flatpak)
Source: ~/.var/app/io.github.shiiion.primehack/config/dolphin-emu (no Hotkeys.ini exists => defaults), upstream shiiion/dolphin HotkeyManager.cpp `LoadDefaults`, MenuBar.cpp. The user's controller mapping is a gamepad (SDL 8BitDo) in WiimoteNew.ini, no keyboard. Defaults assume the Dolphin window/emulation has focus.

| Key | Action |
|---|---|
| Ctrl+O | Open file (hotkey default and menu) ⚠ P/O |
| F10 | Play/pause |
| Esc | Stop |
| Alt+Enter | Fullscreen |
| F11 / Shift+F10 / Shift+F11 / Shift+F9 | Debug step / step over / step out / toggle breakpoint |
| F9 | Screenshot |
| F1..F8 / Shift+F1..F8 | Load / save state slot 1-8 |
| F12 / Shift+F12 | Undo load / undo save state |
| Alt+F5..F9 | Connect Wiimote 1-4 / balance board |
| Ctrl+Shift+O / Ctrl+Shift+W / Ctrl+Shift+R | GBA load / unload / reset ⚠ |
| M | GBA toggle mute |
| Numpad +/- | GBA volume; Numpad 1-4 GBA scale |
| Ctrl+F (menu Search) | Search game list |
| Ctrl+, / Preferences key | Preferences |
| Ctrl+Q / Alt+F4 | Exit |
PrimeHack-specific hotkeys (Unlock Cursor, Center Mouse, noclip, motion lock...) exist but are unbound by default (names in HotkeyManager.cpp). Controller-side: D-pad = beams/visors; Button 2 spring ball; Button 9 grapple (from WiimoteNew.ini).

### Alacritty (BUILT-IN defaults only)
Source: `man 5 alacritty-bindings` (installed). User overrides in ~/.config/alacritty/alacritty.toml skipped as instructed.

| Key | Action |
|---|---|
| Ctrl+Shift+C / Ctrl+Shift+V | Copy / paste |
| Shift+Insert | Paste selection |
| Middle mouse | Paste selection |
| Ctrl+Shift+F / Ctrl+Shift+B | Search forward / backward |
| Ctrl+Shift+Space | Toggle vi mode |
| Ctrl+0 / Ctrl+= / Ctrl++ / Ctrl+- | Reset / increase / decrease font size |
| Shift+PageUp / PageDown / Home / End | Scroll page up/down / top / bottom |
| Ctrl+L | Clear screen (sends ^L); ClearLogNotice |
Search mode: Enter confirm, Esc / Ctrl+C cancel, Ctrl+U clear, Ctrl+W delete word, **Ctrl+P** / Ctrl+N or Up/Down history ⚠ (Ctrl+P). Enter = next match.
Vi mode keys (no modifier; only after Ctrl+Shift+Space): h j k l move, w/b/e word, W/B/E bigword, 0 $ ^ first/last/first-occupied, H/M/L top/mid/bottom, g/G top/bottom, % bracket, { } paragraph, v/V/Ctrl+V selection char/line/block, Alt+V semantic, y yank, Enter open hint, z center, f/F/t/T/;/, inline search, * # semantic search, / ? search, n/N next/prev, i or Esc leave. No binding on P or O in vi mode.

## Browsers, chat, notes, editors

### Brave Origin (Chromium-based)
Source: (from memory, unverified) Chromium/Brave standard shortcuts. No user override config checked. Not read from /opt/brave-origin-bin.
| Key | Action |
|---|---|
| Ctrl+T / Ctrl+W / Ctrl+Shift+T | new tab / close tab / reopen closed tab |
| Ctrl+N / Ctrl+Shift+N | new window / private window |
| Ctrl+L, F6 | focus address bar |
| Ctrl+Tab, Ctrl+Shift+Tab, Ctrl+1..9 | switch tab |
| Ctrl+R, F5, Ctrl+Shift+R | reload / hard reload |
| Alt+Left / Alt+Right | back / forward |
| Ctrl+F, Ctrl+G | find, next match |
| Ctrl+D | bookmark page |
| Ctrl+H, Ctrl+J | history, downloads |
| Ctrl+Shift+Delete | clear browsing data |
| Ctrl+U | view source |
| F12, Ctrl+Shift+I | devtools |
| F11 | fullscreen |
| Ctrl++ / Ctrl+- / Ctrl+0 | zoom |
| Ctrl+Shift+B | toggle bookmarks bar |
| Ctrl+Shift+A | tab search |
| Ctrl+P | print (⚠ P/O) |
| Ctrl+O | open file (⚠ P/O) |
| Ctrl+Shift+O | bookmark manager (⚠ P/O) |
| Ctrl+S | save page |
| Single-key (page-level): Space / Shift+Space | scroll page down/up |
| Single-key: Home / End / PgUp / PgDn / arrows | scroll |
| Built-in video/PDF viewer (unverified): Space play/pause, arrows seek/volume, M mute (video), F fullscreen (video) | media |
| Brave Reader mode, Brave Talk etc. | no single-letter shortcut known |

No bare P or O browser shortcut known (browser-level). Page JS (YouTube etc.) may bind P/O/K/J/L/F/M.

### Chromium
Source: (from memory, unverified) identical to Brave list above (same upstream). Package installed: `chromium`. No config read.
| Key | Action |
|---|---|
| same as Brave table | Ctrl+P print (⚠ P/O), Ctrl+O open file (⚠ P/O), Ctrl+Shift+O bookmark manager (⚠ P/O) |
| Single keys | only Space/arrows/Home/End scrolling; no bare P/O |

### Vesktop (Discord client)
Source: (from memory, unverified) Discord desktop shortcuts (Ctrl+/ opens the in-app list). Local files only checked: ~/.config/vesktop/settings.json has no keybinds (`winCtrlQ: false`). Vesktop own shortcuts: none found.
| Key | Action |
|---|---|
| Ctrl+K | quick switcher |
| Ctrl+/ | show keyboard shortcuts |
| Alt+Up / Alt+Down | previous/next channel |
| Alt+Shift+Up / Down | previous/next unread channel |
| Ctrl+Alt+Up / Down | previous/next server |
| Ctrl+Alt+Shift+Up/Down | next unread server |
| Esc | mark channel read |
| Shift+Esc | mark server read |
| Ctrl+Shift+M | toggle mute |
| Ctrl+Shift+D | toggle deafen |
| Ctrl+E | emoji picker |
| Ctrl+G | GIF picker |
| Ctrl+U | upload file |
| Ctrl+I | inbox |
| Ctrl+P | pinned messages toggle (⚠ P/O) |
| Ctrl+Shift+I / Ctrl+Shift+E? | devtools (Electron, Ctrl+Shift+I) |
| Ctrl+F | search |
| Ctrl+, | user settings |
| Ctrl++ / Ctrl+- / Ctrl+0 | zoom |
| Message edit: Up (empty box) | edit last message |
| Single-key: typing any letter focuses the message box; no bare P/O binding known |

### Whatsie (WhatsApp Web wrapper, Qt WebEngine)
Source: strings of /usr/bin/whatsie (labels only; key codes are compiled in and unreadable), /usr/share/doc/whatsie/README.md (no shortcut list). WhatsApp Web keys from memory, unverified.
Whatsie (verified text): `Ctrl+,` opens Settings; `F11` or `Esc` exits full screen; `F5` reloads. Actions that exist in its menu with unknown keys: Reload, Mute sounds, Toggle theme, Zoom in, Zoom out, Reset zoom, Full screen, Settings, About, Quit, Hide to tray. A ShortcutsDialog class exists in the binary; open it in-app to read keys.
| Key | Action |
|---|---|
| Ctrl+, | Whatsie settings (verified) |
| F5 | reload (verified from string) |
| F11 / Esc | full screen / exit (verified from string) |
| Ctrl+= / Ctrl+- / Ctrl+0 | zoom in/out/reset (guess, unverified) |
| Ctrl+Alt+N | WhatsApp: new chat (unverified) |
| Ctrl+Alt+/ | search chats (unverified) |
| Ctrl+Alt+Shift+F | search in chat (unverified) |
| Ctrl+Alt+E | archive chat (unverified) |
| Ctrl+Alt+Shift+M | mute chat (unverified) |
| Ctrl+Alt+Shift+U | mark unread (unverified) |
| Ctrl+Alt+Backspace | delete chat (unverified) |
| Ctrl+Alt+Shift+N | new group (unverified) |
| Ctrl+Alt+P | open profile (⚠ P/O, unverified) |
| Ctrl+Alt+Shift+P | pin/unpin chat (⚠ P/O, unverified) |
| Ctrl+Alt+Shift+] / [ | next / previous chat (unverified) |
| Ctrl+Alt+, | WhatsApp settings (unverified) |
| Esc | close open panel/chat |
No bare-letter shortcuts known.

### Telegram Desktop
Source: ~/.local/share/TelegramDesktop/tdata/shortcuts-default.json (verified, v7004007). Custom file shortcuts-custom.json: empty (`[]`), no overrides.
| Key | Action |
|---|---|
| Ctrl+0 | Saved Messages |
| Ctrl+1 | first pinned chat / all chats |
| Ctrl+2..7 | pinned chat N / folder N-1 |
| Ctrl+8 | pinned chat 8 / last folder |
| Ctrl+9 | archive |
| Ctrl+F | search |
| Ctrl+J | contacts |
| Ctrl+L | lock Telegram |
| Ctrl+M | minimize |
| Ctrl+Q | quit |
| Ctrl+R | read chat / record voice |
| Ctrl+S | stash message |
| Ctrl+W, Ctrl+F4 | close |
| Ctrl+\ | chat menu |
| Ctrl+] | chat preview |
| Ctrl+PgUp / PgDn, Alt+Up / Down | previous/next chat |
| Ctrl+Shift+Up / Down | previous/next folder |
| Ctrl+Alt+Home / End | first/last chat |
| Ctrl+Shift+T | reopen closed window |
| Ctrl+Shift+W | close other windows |
| Media keys | play/stop/prev/next/pause |
| Unbound by default: account1-6, message send variants, silent/scheduled send, toggle webpage preview, show scheduled, archive chat, record round, rich editor, AI compose, media viewer video fullscreen | |
| Hard-coded (from memory, unverified): Ctrl+B/I/U/Shift+X/Shift+M/Shift+K/Ctrl+K formatting in input; Up edit last message; Esc close; media viewer: arrows, Space, F? | |
Bare P/O: none in default file. ⚠ P/O: none found.

### Joplin desktop
Source: default keymap extracted from /usr/lib/joplin-desktop/app.asar (main-html.bundle.js), Linux (Ctrl) column. User keymap ~/.config/joplin-desktop/keymap-desktop.json: absent (no overrides).
| Key | Action |
|---|---|
| Ctrl+N | new note |
| Ctrl+T | new to-do |
| Ctrl+P | Goto Anything (⚠ P/O) |
| Ctrl+Shift+P | command palette (⚠ P/O) |
| Ctrl+Shift+O | focus toolbar (⚠ P/O) |
| Ctrl+Shift+S | focus sidebar |
| Ctrl+Shift+L | focus note list |
| Ctrl+Shift+N | focus note title |
| Ctrl+Shift+B | focus note body |
| F6 | focus search |
| Ctrl+F | search in note |
| Ctrl+S | synchronize |
| Ctrl+, | preferences |
| Ctrl+E | edit in external editor |
| Ctrl+L | toggle visible panes |
| Ctrl+Alt+E | toggle editors (markdown/rich) |
| Ctrl+Alt+V | toggle editor plugin panel |
| F10 | toggle sidebar |
| F11 | toggle note list |
| Ctrl+Shift+M | toggle menu bar |
| Ctrl+M | toggle Tab moves focus |
| Ctrl+Alt+N | open note in new window |
| Ctrl+Alt+T | set tags |
| Shift+Alt+L | link to note |
| Ctrl+Alt+I | toggle AI chat |
| Ctrl+Alt+1/2/3 | switch profile |
| Ctrl+B / Ctrl+I / Ctrl+K / Ctrl+` | bold / italic / link / code |
| Ctrl+Alt+- | bulleted list |
| Ctrl+D / Shift+Ctrl+D | delete / duplicate line |
| Alt+Up / Alt+Down | swap line |
| Ctrl+[ / Ctrl+] | indent less/more |
| Ctrl+/ | toggle comment |
| Ctrl+Alt+S | sort selected lines |
| Ctrl+Shift+T | insert date/time |
| Ctrl+Shift+V / Ctrl+Shift+Alt+V | paste as text / as markdown |
| Ctrl+Z / Ctrl+Y | undo / redo |
| Ctrl+0 | zoom actual size |
| F1 | help |
| Ctrl+W / Ctrl+Q | close window / quit |
Bare P/O: none (note list: Space toggles to-do, Enter opens, Delete trashes; unverified).

### VSCodium
Source: no user keybindings.json (~/.config/VSCodium/User has only settings.json: no keybinds); no user extensions with keybindings (only ms-python.python globalStorage; no ~/.vscode-oss/extensions). Default keys from memory, unverified.
| Key | Action |
|---|---|
| Ctrl+P | quick open file (⚠ P/O) |
| Ctrl+Shift+P, F1 | command palette (⚠ P/O) |
| Ctrl+O | open file (⚠ P/O) |
| Ctrl+K Ctrl+O | open folder (⚠ P/O chord) |
| Ctrl+Shift+O | go to symbol in file (⚠ P/O) |
| Ctrl+Alt+O? | not a default |
| Ctrl+K P | copy path of active file (⚠ P/O chord) |
| Ctrl+K O | show opened file in new window (⚠ P/O chord) |
| Ctrl+Shift+P then typed text | commands |
| Ctrl+Shift+E / F / G / D / X | explorer / search / SCM / debug / extensions |
| Ctrl+` | terminal |
| Ctrl+B | toggle sidebar |
| Ctrl+S, Ctrl+Shift+S | save, save as |
| Ctrl+W | close editor |
| Ctrl+F / Ctrl+H | find / replace |
| Ctrl+Shift+F | find in files |
| Ctrl+G | go to line |
| Ctrl+T | go to symbol in workspace |
| F12 / Alt+F12 / Shift+F12 | definition / peek / references |
| F2 | rename symbol |
| Ctrl+/ | toggle comment |
| Ctrl+D | add next occurrence |
| Alt+Up/Down | move line |
| Shift+Alt+Up/Down | copy line |
| Ctrl+Shift+K | delete line |
| Ctrl+Space | suggest |
| Ctrl+. | quick fix |
| Ctrl+\ | split editor |
| Ctrl+Tab | cycle editors |
| Ctrl+Shift+T | reopen closed editor |
| F5 / Shift+F5 / F9 / F10 / F11 | debug start/stop/breakpoint/step over/into |
| Ctrl+K Z | zen mode |
Single bare letters: none in default editor (typing text). In vim-like extensions P/O would be paste/open line; not installed.

### Steam client
Source: /usr/share/doc/steam/README (no key list). (from memory, unverified) Steam shortcuts.
| Key | Action |
|---|---|
| Shift+Tab | open in-game overlay (default) |
| F12 | screenshot (in game) |
| F11 | fullscreen toggle in Steam window (unverified) |
| Ctrl+Shift+... | none known |
| Ctrl+F | find in library/store (unverified) |
| Ctrl+Alt+... | none known |
| Big Picture: gamepad-centric; Steam button / Guide, B back, Y search, X menu; keyboard: arrows, Enter, Esc | navigation |
| Overlay web browser: Ctrl+L address bar, F5 reload (unverified) |
Steam keybinds vs P/O: none known. ⚠ P/O: none known.

