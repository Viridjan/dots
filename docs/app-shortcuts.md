# App shortcuts

Built-in keyboard shortcuts of the launcher apps in use (DMS launcher history + apps
opened by keybind), collected 2026-12-08 from each app's installed files, its CLI
command list, upstream source or official docs. Every section says its source;
entries marked "(from memory, unverified)" come from general knowledge only.
System-wide shortcuts (niri, fish, alacritty overrides) come from `shortcuts`.
Games, launch scripts (Battle.net, Windows VM, Unsloth Studio) and apps no longer
installed are not listed. ⚠ P/O marks a binding on P or O. The Changeable
column says whether the app lets you reassign that key; each app's section says where.

## P and O without a modifier

| App | Where | Keys | Changeable |
|---|---|---|---|
| SolidCraft | sketch | **P** = Project, **O** = Offset (read from `solidcraft-cli commands`) | No |
| FreeCAD | Sketcher | **P** = parallel constraint, **O** = point-on-object constraint; anywhere: V then O / V then P = orthographic / perspective view | Yes |
| rmpc | anywhere | **p** = pause/play; **o** then **p** = decoders, **o** then **o** = outputs (read from `rmpc config`) | Yes |
| cliamp | anywhere | **p** = playlist manager, **o** = file browser | No |
| Thunderbird | message list | **P** = previous unread message | No |
| Bambu Studio | 3D view | **P** = paint seam gizmo | No |
| Quiver Launcher | item focused | **O** = options menu | Yes |
| PhotoCraft | Select Mask | **O** = onion skin, **P** = show original (partly verified) | Yes |
| VectorCraft | canvas | **P** probably Pen tool (unverified) | Yes |
| Nautilus, Dux Files | file list | P/O start type-ahead (jump to a name) | No |

## Craft suite

Mod = Ctrl on Linux (Cmd in GridCraft/PhotoCraft/VectorCraft tables = same Mod key, i.e. Ctrl on Linux; assumed from the shared craft UI toolkit, not tested). Lists are every shortcut in the app's own command registry (`<app>-cli commands`), not a curated subset; the 10-30 most common ones are in the Main block.

No user keymap overrides found: photocraft `alternateShortcuts` = {} in ~/.config/photocraft/preferences.json; wordcraft `[keyboard]` empty in ~/.config/wordcraft/config.toml; vectorcraft/gridcraft/mailcraft/pdfcraft configs hold no shortcut keys.

### MailCraft

Changeable: **No** — no shortcut editor found.
Source: `mailcraft-cli commands --json` (the app's command registry, read-only; /usr/bin/mailcraft-cli), README /usr/share/doc/mailcraft/README.md says keyboard "works the grid as it does in Outlook".
Main: Mod+N new email, Mod+R reply, Mod+Shift+R reply all, Mod+F forward, Mod+Enter / Alt+S send, Delete, Backspace archive, Mod+Q / Mod+U mark read/unread, Mod+1..4 Mail/Calendar/People/Tasks, Mod+E / F3 search, F9 send/receive. No letter-only keys; no plain P or O. Mod+O = Open Mailbox (not a letter-only key).
| Key | Action | Changeable |
|---|---|---|
| `Mod+O` | Open Mailbox (`file.open`) | No |
| `Mod+Shift+S` | Save Mailbox (`file.save`) | No |
| `Mod+Z` | Undo (`edit.undo`) | No |
| `Mod+Y / Mod+Shift+Z` | Redo (`edit.redo`) | No |
| `Mod+A` | Select All (`mail.selectAll`) | No |
| `ArrowDown / Shift+ArrowDown` | Next Message (`mail.next`) | No |
| `ArrowUp / Shift+ArrowUp` | Previous Message (`mail.previous`) | No |
| `Home / Shift+Home` | First Message (`mail.first`) | No |
| `End / Shift+End` | Last Message (`mail.last`) | No |
| `PageDown / Shift+PageDown` | Page Down (`mail.pageDown`) | No |
| `PageUp / Shift+PageUp` | Page Up (`mail.pageUp`) | No |
| `ArrowRight` | Expand Conversation (`mail.expandConversation`) | No |
| `ArrowLeft` | Collapse Conversation (`mail.collapseConversation`) | No |
| `Delete / Mod+D` | Delete (`mail.delete`) | No |
| `Shift+Delete` | Delete Permanently (`mail.deletePermanently`) | No |
| `Backspace` | Archive (`mail.archive`) | No |
| `Mod+Shift+V` | Move to Folder (`mail.move`) | No |
| `Mod+Shift+Y` | Copy to Folder (`mail.copy`) | No |
| `Mod+Q` | Mark as Read (`mail.markRead`) | No |
| `Mod+U` | Mark as Unread (`mail.markUnread`) | No |
| `Insert` | Follow Up (`mail.flag`) | No |
| `Mod+Alt+J` | Not Junk (`mail.notJunk`) | No |
| `Mod+N` | New Email (`mail.new`) | No |
| `Mod+R` | Reply (`mail.reply`) | No |
| `Mod+Shift+R` | Reply All (`mail.replyAll`) | No |
| `Mod+F` | Forward (`mail.forward`) | No |
| `Mod+Alt+F` | Forward as Attachment (`mail.forwardAsAttachment`) | No |
| `Mod+K` | Check Names (`compose.checkNames`) | No |
| `Mod+Enter / Alt+S` | Send (`compose.send`) | No |
| `Mod+S` | Save Draft (`compose.saveDraft`) | No |
| `Escape` | Close Message (`compose.close`) | No |
| `Mod+Shift+G` | Word Count (`review.wordCount`) | No |
| `F7` | Spelling & Grammar (`review.spelling`) | No |
| `Mod+Y` | Go to Folder (`folder.select`) | No |
| `Mod+Shift+E` | New Folder (`folder.new`) | No |
| `F2` | Rename Folder (`folder.rename`) | No |
| `Mod+1` | Mail (`view.mail`) | No |
| `Mod+2` | Calendar (`view.calendar`) | No |
| `Mod+3` | People (`view.people`) | No |
| `Mod+4` | Tasks (`view.tasks`) | No |
| `Mod+E / F3` | Search (`view.search`) | No |
| `Mod+Alt+1` | Day (`view.day`) | No |
| `Mod+Alt+2` | Work Week (`view.workWeek`) | No |
| `Mod+Alt+3` | Week (`view.week`) | No |
| `Mod+Alt+4` | Month (`view.month`) | No |
| `Mod+G` | Go to Date (`view.goToDate`) | No |
| `Mod+Plus` | Zoom In (`view.zoomIn`) | No |
| `Mod+Minus` | Zoom Out (`view.zoomOut`) | No |
| `Mod+0` | Actual Size (`view.zoomReset`) | No |
| `Mod+Shift+A` | New Appointment (`calendar.new`) | No |
| `Mod+Shift+Q` | New Meeting (`calendar.newMeeting`) | No |
| `Mod+Alt+R` | Reply with Meeting (`calendar.fromMessage`) | No |
| `Mod+A` | Select All (`calendar.selectAll`) | No |
| `Mod+Shift+C` | New Contact (`people.new`) | No |
| `Mod+Shift+K` | New Task (`tasks.new`) | No |
| `F9` | Send/Receive All Folders (`sync.request`) | No |

### PdfCraft

Changeable: **Yes** — Settings → Keyboard shortcuts ("Reset all shortcuts").
Source: /usr/bin/pdfcraft strings only (no `commands` CLI; in-app Help > Keyboard shortcuts = `help.shortcuts` is the authoritative list). LOW reliability: the table is embedded as `id Label <key>` runs where a bare trailing letter looks like Cmd(Ctrl)+letter, but run boundaries are ambiguous. Items marked ? are guesses from that parse.
| Key | Action | Changeable |
|---|---|---|
| `Ctrl+O` | Open (file.open) | Yes |
| `Ctrl+W` | Close file (file.close) | Yes |
| `Ctrl+Z` / `Ctrl+Shift+Z` | Undo / Redo (edit.undo/redo) | Yes |
| `Ctrl+X` `Ctrl+C` `Ctrl+V` `Ctrl+A` | Cut / Copy / Paste / Select all | Yes |
| `Delete` / `Backspace` | edit.delete | Yes |
| `Ctrl+G` / `F3` | Find Next (text editor) | Yes |
| `Ctrl+Shift+G` | Find Previous | Yes |
| `Ctrl+T` | Mark page verified (OCR review) / character panel (text editor) | Yes |
| `F8` / `Shift+F8` | Next / previous uncertain word (OCR review) | Yes |
| `F4` | Show/hide side panel | Yes |
| `F8` | Toggle interface (view.toggle_interface) | Yes |
| `F11` | Full screen with menu bar | Yes |
| `F10`, `F6`, `Alt+F7`, `Alt+F8` | focus menu bar, previous pane, move window, size window | Yes |
| `Tab` / `Shift+Tab` | Show/hide panels (keep tools) / next tab(?) | Yes |
| `Ctrl+Shift+U` `Ctrl+Shift+B` `Ctrl+Shift+I` `Ctrl+Shift+/` | text editor: underline / faux bold / faux italic / strikethrough | Yes |
| `Ctrl+Shift+K` | text editor: all caps | Yes |
| `Ctrl+Alt+Shift+H` | text editor: hyphenate | Yes |
| `Alt+Up/Down` | leading less/more (text editor); with Ctrl more | Yes |
| `Alt+Left/Right` | tracking less/more (text editor) | Yes |
| `Ctrl+Enter` | text editor commit | Yes |
| `Ctrl+.` | text editor cancel | Yes |
| `Ctrl+Z` | Undo last review change | Yes |
| `Ctrl+0`? `Ctrl+B`? `Ctrl+R`?, `Ctrl+N`?, `Ctrl+J`?, `Ctrl+,`? | actual size?/add bookmark?/rulers?/go to page?/JavaScript console?/preferences? (bare trailing letters 0, B, R, N, J, `,` after those labels; unverified) | Yes |
| `[` / `]` | Previous / Next view (view.previous_view / next_view) | Yes |
| Page Up / Page Down / Ctrl+Up | previous / next page; up a folder level (file picker) | Yes |
No single-letter P or O binding found. (Ctrl+O = Open.)

### WordCraft

Changeable: **Yes** — Customize Keyboard.
Source: `wordcraft-cli commands --json` (command registry). Word-compatible keymap; MCP server `wordcraft` failed to connect but the CLI worked.
Main: Mod+N/O/S/P/W, Mod+Z/Y, Mod+X/C/V, Mod+F find, Mod+H replace, Mod+B/I/U, Mod+L/E/R/J align, Mod+Alt+1/2/3 headings, F7 spelling, F12 save as, Mod+Shift+E track changes. No single plain letter keys (only Enter/Tab/arrows/F-keys/Delete/Backspace/Escape). No plain P or O. Related: Mod+O Open, Mod+P Print, Mod+Alt+P Print Layout, Mod+Alt+O Outline view, Mod+Shift+P Font Size, Alt+Shift+P Insert Page Field.
| Key | Action | Changeable |
|---|---|---|
| `Enter` | New Paragraph (`text.newParagraph`) | Yes |
| `Shift+Enter` | Line Break (`text.lineBreak`) | Yes |
| `Mod+Enter` | Page Break (`text.pageBreak`) | Yes |
| `Mod+Shift+Enter` | Column Break (`text.columnBreak`) | Yes |
| `Tab` | Tab (`text.tab`) | Yes |
| `Shift+Tab` | Shift+Tab (`text.backTab`) | Yes |
| `Mod+Tab` | Tab Character (`text.insertTab`) | Yes |
| `Backspace` | Backspace (`text.backspace`) | Yes |
| `Delete` | Delete (`text.delete`) | Yes |
| `Mod+Backspace / Alt+Backspace` | Delete Previous Word (`text.deleteWordBack`) | Yes |
| `Mod+Shift+Backspace` | Delete Previous Sentence (`text.deleteSentenceBack`) | Yes |
| `Mod+Delete / Alt+Delete` | Delete Next Word (`text.deleteWordForward`) | Yes |
| `Mod+Shift+Space` | Nonbreaking Space (`text.nbsp`) | Yes |
| `Mod+Shift+-` | Nonbreaking Hyphen (`text.nbHyphen`) | Yes |
| `Mod+-` | Optional Hyphen (`text.optionalHyphen`) | Yes |
| `Alt+X` | Toggle Unicode Character (`text.toggleUnicode`) | Yes |
| `Mod+Alt+-` | Em Dash (`text.emDash`) | Yes |
| `Mod+Alt+C` | Copyright Sign (`text.copyright`) | Yes |
| `Mod+Alt+R` | Registered Sign (`text.registered`) | Yes |
| `Mod+Alt+T` | Trademark Sign (`text.trademark`) | Yes |
| `Mod+Alt+.` | Ellipsis (`text.ellipsis`) | Yes |
| `Left` | Left (`caret.left`) | Yes |
| `Right` | Right (`caret.right`) | Yes |
| `Up` | Up (`caret.up`) | Yes |
| `Down` | Down (`caret.down`) | Yes |
| `Mod+Left / Alt+Left` | Word Left (`caret.wordLeft`) | Yes |
| `Mod+Right / Alt+Right` | Word Right (`caret.wordRight`) | Yes |
| `Home` | Line Start (`caret.home`) | Yes |
| `End` | Line End (`caret.end`) | Yes |
| `Mod+Up / Alt+Up` | Paragraph Up (`caret.paraUp`) | Yes |
| `Mod+Down / Alt+Down` | Paragraph Down (`caret.paraDown`) | Yes |
| `Mod+Home` | Document Start (`caret.docStart`) | Yes |
| `Mod+End` | Document End (`caret.docEnd`) | Yes |
| `PageUp` | Page Up (`caret.pageUp`) | Yes |
| `PageDown` | Page Down (`caret.pageDown`) | Yes |
| `Mod+A` | Select All (`select.all`) | Yes |
| `Escape` | Collapse Selection (`select.collapse`) | Yes |
| `Mod+Shift+F8` | Column Selection (`select.column`) | Yes |
| `Mod+Z` | Undo (`edit.undo`) | Yes |
| `Mod+Y / Mod+Shift+Z` | Redo (`edit.redo`) | Yes |
| `Mod+X` | Cut (`edit.cut`) | Yes |
| `Mod+C / Mod+Insert` | Copy (`edit.copy`) | Yes |
| `Mod+F3` | Spike (`edit.spike`) | Yes |
| `Mod+Shift+F3` | Insert Spike (`edit.insertSpike`) | Yes |
| `Mod+V / Shift+Insert` | Paste (`edit.paste`) | Yes |
| `Mod+Shift+Alt+V` | Paste: Keep Text Only (`edit.pasteText`) | Yes |
| `Mod+F` | Find (`edit.find`) | Yes |
| `Mod+G / F3 / Shift+F4 / Mod+PageDown` | Find Next (`edit.findNext`) | Yes |
| `Mod+PageUp` | Find Previous (`edit.findPrevious`) | Yes |
| `Mod+H` | Find and Replace (`edit.findReplace`) | Yes |
| `Mod+Alt+G / F5` | Go To (`edit.goto`) | Yes |
| `Shift+F5 / Mod+Alt+Z` | Go Back (`edit.goBack`) | Yes |
| `Mod+Shift+C` | Copy Formatting (`edit.copyFormat`) | Yes |
| `Mod+Shift+V` | Paste Formatting (`edit.pasteFormat`) | Yes |
| `Mod+Alt+V` | Paste Special (`edit.pasteSpecial`) | Yes |
| `Mod+B` | Bold (`format.bold`) | Yes |
| `Mod+I` | Italic (`format.italic`) | Yes |
| `Mod+U` | Underline (`format.underline`) | Yes |
| `Mod+Shift+D` | Double Underline (`format.doubleUnderline`) | Yes |
| `Mod+Shift+W` | Underline Words Only (`format.wordUnderline`) | Yes |
| `Mod+Shift+X` | Strikethrough (`format.strikethrough`) | Yes |
| `Mod+=` | Subscript (`format.subscript`) | Yes |
| `Mod+Shift+=` | Superscript (`format.superscript`) | Yes |
| `Mod+Shift+A` | All Caps (`format.allCaps`) | Yes |
| `Mod+Shift+K` | Small Caps (`format.smallCaps`) | Yes |
| `Mod+Shift+H` | Hidden (`format.hidden`) | Yes |
| `Mod+Shift+F` | Font (`format.font`) | Yes |
| `Mod+Shift+P` | Font Size (`format.size`) | Yes |
| `Mod+Shift+. / Mod+Shift+>` | Increase Font Size (`format.growFont`) | Yes |
| `Mod+Shift+, / Mod+Shift+<` | Decrease Font Size (`format.shrinkFont`) | Yes |
| `Mod+]` | Grow Font 1 Point (`format.growFont1`) | Yes |
| `Mod+[` | Shrink Font 1 Point (`format.shrinkFont1`) | Yes |
| `Mod+Alt+H` | Text Highlight Color (`format.highlight`) | Yes |
| `Shift+F3` | Change Case (`format.changeCase`) | Yes |
| `Mod+Space` | Reset Character Formatting (`format.resetChar`) | Yes |
| `Mod+D` | Font Dialog (`format.fontDialog`) | Yes |
| `Mod+L` | Align Left (`para.alignLeft`) | Yes |
| `Mod+E` | Center (`para.alignCenter`) | Yes |
| `Mod+R` | Align Right (`para.alignRight`) | Yes |
| `Mod+J` | Justify (`para.justify`) | Yes |
| `Mod+Shift+J` | Distributed (`para.distribute`) | Yes |
| `Mod+M` | Increase Indent (`para.indent`) | Yes |
| `Mod+Shift+M` | Decrease Indent (`para.outdent`) | Yes |
| `Mod+T` | Hanging Indent (`para.hangingIndent`) | Yes |
| `Mod+Shift+T` | Reduce Hanging Indent (`para.removeHanging`) | Yes |
| `Mod+1` | Single Spacing (`para.single`) | Yes |
| `Mod+2` | Double Spacing (`para.double`) | Yes |
| `Mod+5` | 1.5 Line Spacing (`para.oneAndHalf`) | Yes |
| `Mod+0` | Add Space Before Paragraph (`para.addSpaceBefore`) | Yes |
| `Mod+Q` | Reset Paragraph Formatting (`para.reset`) | Yes |
| `Mod+Shift+N` | Normal Style (`para.normal`) | Yes |
| `Mod+Alt+1` | Heading 1 (`para.heading1`) | Yes |
| `Mod+Alt+2` | Heading 2 (`para.heading2`) | Yes |
| `Mod+Alt+3` | Heading 3 (`para.heading3`) | Yes |
| `Mod+Shift+L` | Bullets (`para.bullets`) | Yes |
| `Alt+Shift+Up` | Move Paragraph Up (`para.moveUp`) | Yes |
| `Alt+Shift+Down` | Move Paragraph Down (`para.moveDown`) | Yes |
| `Alt+Shift+Left` | Promote (`para.promote`) | Yes |
| `Alt+Shift+Right` | Demote (`para.demote`) | Yes |
| `Mod+Alt+Shift+S` | Styles Pane (`styles.pane`) | Yes |
| `Mod+Shift+S` | Apply Styles (`styles.apply`) | Yes |
| `Shift+F1` | Style Inspector (`styles.inspector`) | Yes |
| `Mod+Shift+8 / Mod+8` | Show/Hide ¶ (`view.marks`) | Yes |
| `Mod+Alt+P` | Print Layout (`view.printLayout`) | Yes |
| `Mod+Alt+N` | Draft (`view.draft`) | Yes |
| `Mod+Alt+O` | Outline (`view.outline`) | Yes |
| `Mod+Alt+S` | Split (`view.split`) | Yes |
| `F11` | Full Screen (`view.fullScreen`) | Yes |
| `Alt+Shift+=` | Expand (`outline.expand`) | Yes |
| `Alt+Shift+-` | Collapse (`outline.collapse`) | Yes |
| `Alt+Shift+1` | Show Level 1 (`outline.showLevel1`) | Yes |
| `Alt+Shift+2` | Show Level 2 (`outline.showLevel2`) | Yes |
| `Alt+Shift+3` | Show Level 3 (`outline.showLevel3`) | Yes |
| `Alt+Shift+4` | Show Level 4 (`outline.showLevel4`) | Yes |
| `Alt+Shift+5` | Show Level 5 (`outline.showLevel5`) | Yes |
| `Alt+Shift+6` | Show Level 6 (`outline.showLevel6`) | Yes |
| `Alt+Shift+7` | Show Level 7 (`outline.showLevel7`) | Yes |
| `Alt+Shift+8` | Show Level 8 (`outline.showLevel8`) | Yes |
| `Alt+Shift+9` | Show Level 9 (`outline.showLevel9`) | Yes |
| `Alt+Shift+A` | Show All Levels (`outline.showAll`) | Yes |
| `Alt+Shift+L` | Show First Line Only (`outline.firstLineOnly`) | Yes |
| `Mod+K` | Link (`insert.link`) | Yes |
| `Mod+Shift+F5` | Bookmark (`insert.bookmark`) | Yes |
| `Mod+F9` | Field (`insert.field`) | Yes |
| `Alt+Shift+D` | Insert Date Field (`insert.dateField`) | Yes |
| `Alt+Shift+T` | Insert Time Field (`insert.timeField`) | Yes |
| `Alt+Shift+P` | Insert Page Field (`insert.pageField`) | Yes |
| `Alt+=` | Equation (`insert.equation`) | Yes |
| `Mod+Alt+M` | New Comment (`review.newComment`) | Yes |
| `Mod+Shift+E` | Track Changes (`review.trackChanges`) | Yes |
| `Mod+Shift+G` | Word Count (`review.wordCount`) | Yes |
| `F7 / Alt+F7` | Spelling & Grammar (`review.spelling`) | Yes |
| `Shift+F7` | Thesaurus (`review.thesaurus`) | Yes |
| `Mod+N` | New (`file.new`) | Yes |
| `Mod+O / Mod+F12 / Mod+Alt+F2` | Open (`file.open`) | Yes |
| `Mod+S / Shift+F12 / Alt+Shift+F2` | Save (`file.save`) | Yes |
| `F12 / Alt+F2` | Save As (`file.saveAs`) | Yes |
| `Mod+P / Mod+Shift+F12 / Mod+F2 / Mod+Alt+I` | Print (`file.print`) | Yes |
| `Mod+W / Mod+F4` | Close (`file.close`) | Yes |
| `Mod+Alt+F` | Insert Footnote (`references.footnote`) | Yes |
| `Mod+Alt+D` | Insert Endnote (`references.endnote`) | Yes |
| `Alt+Shift+> / Alt+Shift+.` | Next Footnote (`references.nextFootnote`) | Yes |
| `F9` | Update Field (`references.updateFields`) | Yes |
| `Alt+F9` | Field Codes (`view.fieldCodes`) | Yes |
| `Shift+F9` | Toggle Field Codes (`fields.toggleCode`) | Yes |
| `Mod+Shift+F9` | Unlink Fields (`fields.unlink`) | Yes |
| `Mod+F11` | Lock Fields (`fields.lock`) | Yes |
| `Mod+Shift+F11` | Unlock Fields (`fields.unlock`) | Yes |
| `Alt+F1` | Next Field (`fields.next`) | Yes |
| `Shift+F11 / Alt+Shift+F1` | Previous Field (`fields.previous`) | Yes |
| `Alt+Shift+E` | Edit Recipient List (`mailings.editRecipients`) | Yes |
| `Alt+Shift+F` | Insert Merge Field (`mailings.insertField`) | Yes |
| `Alt+Shift+K` | Preview Results (`mailings.preview`) | Yes |
| `Alt+Shift+N` | Finish & Merge (`mailings.finish`) | Yes |
| `Alt+Shift+M` | Print Documents (`mailings.printDocuments`) | Yes |
| `Alt+Shift+I` | Mark Citation (`references.markCitation`) | Yes |
| `Alt+Shift+X` | Mark Entry (`references.markEntry`) | Yes |
| `F4` | Repeat (`edit.repeat`) | Yes |
| `Alt+F8` | Macros (`tools.macros`) | Yes |
| `Alt+Q` | Search (`tools.search`) | Yes |
| `Alt+F3` | AutoText (`insert.autoText`) | Yes |
| `Alt+Shift+R` | Link to Previous (`layout.linkToPrevious`) | Yes |
| `F8` | Extend Selection (`select.extend`) | Yes |
| `Mod+Alt+Space` | Read Aloud (`review.readAloud`) | Yes |

### GridCraft

Changeable: **No** — no shortcut editor found.
Source: `gridcraft-cli commands --json` (registry). Cmd = Ctrl on Linux (assumed). Excel-compatible. Single no-modifier keys: Space (toggle checkbox in a checkbox cell), Delete, Escape, F2/F3/F7/F9. No plain P or O.
| Key | Action | Changeable |
|---|---|---|
| `Cmd+N` | New Workbook (`file.new`) | No |
| `Cmd+O` | Open… (`file.open`) | No |
| `Cmd+S` | Save (`file.save`) | No |
| `Cmd+Shift+S` | Save As… (`file.saveAs`) | No |
| `Cmd+W` | Close (`file.close`) | No |
| `Ctrl+Enter` | Fill Range With Input (`range.fill`) | No |
| `Ctrl+.` | Next Corner of Selection (`selection.nextCorner`) | No |
| `Cmd+A` | Select All (`edit.selectAll`) | No |
| `Ctrl+Shift+8` | Select Current Region (`selection.currentRegion`) | No |
| `Shift+Space` | Select Entire Row (`selection.row`) | No |
| `Ctrl+Space` | Select Entire Column (`selection.column`) | No |
| `Ctrl+G` | Go To… (`edit.goTo`) | No |
| `Cmd+Z` | Undo (`edit.undo`) | No |
| `Cmd+Y` | Redo (`edit.redo`) | No |
| `Cmd+C` | Copy (`edit.copy`) | No |
| `Cmd+X` | Cut (`edit.cut`) | No |
| `Cmd+V` | Paste (`edit.paste`) | No |
| `Ctrl+Alt+V` | Paste Special… (`edit.pasteSpecial`) | No |
| `Escape` | Cancel Copy (`edit.clearClipboard`) | No |
| `Delete` | Clear Contents (`edit.clearContents`) | No |
| `Cmd+D` | Fill Down (`edit.fillDown`) | No |
| `Cmd+R` | Fill Right (`edit.fillRight`) | No |
| `Ctrl+E` | Flash Fill (`edit.flashFill`) | No |
| `Cmd+F` | Find… (`edit.find`) | No |
| `Ctrl+H` | Replace… (`edit.replace`) | No |
| `F2` | Edit Cell (`edit.beginEdit`) | No |
| `Cmd+B` | Bold (`home.bold`) | No |
| `Cmd+I` | Italic (`home.italic`) | No |
| `Cmd+U` | Underline (`home.underline`) | No |
| `Cmd+Shift+X` | Strikethrough (`home.strikethrough`) | No |
| `Cmd+Shift+>` | Increase Font Size (`home.increaseFontSize`) | No |
| `Cmd+Shift+<` | Decrease Font Size (`home.decreaseFontSize`) | No |
| `Cmd+1` | Format Cells… (`home.formatCells`) | No |
| `Cmd+L` | Align Left (`home.alignLeft`) | No |
| `Cmd+E` | Center (`home.alignCenter`) | No |
| `Ctrl+Alt+Tab` | Increase Indent (`home.increaseIndent`) | No |
| `Ctrl+Alt+Shift+Tab` | Decrease Indent (`home.decreaseIndent`) | No |
| `Ctrl+Shift+%` | Percent Style (`home.percent`) | No |
| `Cmd+9` | Hide Rows (`home.hideRows`) | No |
| `Cmd+0` | Hide Columns (`home.hideColumns`) | No |
| `Cmd+Shift+9` | Unhide Rows (`home.unhideRows`) | No |
| `Cmd+Shift+0` | Unhide Columns (`home.unhideColumns`) | No |
| `Ctrl+Shift+=` | Insert Sheet Rows (`home.insertRows`) | No |
| `Cmd+-` | Delete Sheet Rows (`home.deleteRows`) | No |
| `Shift+F11` | Insert Sheet (`home.insertSheet`) | No |
| `Ctrl+PageDown` | Next Sheet (`sheet.next`) | No |
| `Ctrl+PageUp` | Previous Sheet (`sheet.previous`) | No |
| `Cmd+T` | Table (`insert.table`) | No |
| `Cmd+K` | Link (`insert.link`) | No |
| `Shift+F2` | New Note (`review.newNote`) | No |
| `Cmd+Shift+F2` | New Comment (`review.newComment`) | No |
| `Ctrl+Shift+L` | Filter (`data.filter`) | No |
| `Alt+Shift+Right` | Group (`data.group`) | No |
| `Alt+Shift+Left` | Ungroup (`data.ungroup`) | No |
| `Cmd+Shift+T` | AutoSum (`formulas.autoSum`) | No |
| `Shift+F3` | Insert Function… (`formulas.insertFunction`) | No |
| `Cmd+F3` | Name Manager (`formulas.nameManager`) | No |
| `Cmd+Shift+F3` | Create from Selection (`formulas.createFromSelection`) | No |
| `F3` | Paste Names… (`formulas.pasteName`) | No |
| `Ctrl+[` | Select Precedents (`formulas.selectPrecedents`) | No |
| `Ctrl+]` | Select Dependents (`formulas.selectDependents`) | No |
| `Ctrl+`` | Show Formulas (`formulas.showFormulas`) | No |
| `F9` | Calculate Now (`formulas.calculateNow`) | No |
| `Shift+F9` | Calculate Sheet (`formulas.calculateSheet`) | No |
| `Ctrl+8` | Show Outline Symbols (`view.showOutlineSymbols`) | No |
| `Ctrl+6` | Show Objects (`view.showObjects`) | No |
| `Space` | Toggle Checkbox (`cell.toggleCheckbox`) | No |
| `F7` | Spelling (`review.spelling`) | No |
| `Alt+F5` | Refresh (`pivot.refresh`) | No |
| `Cmd+Alt+F5` | Refresh All (`data.refreshAll`) | No |
| `Ctrl+Alt+Shift+M` | Python Output (`python.output`) | No |
| `Cmd+P` | Print… (`file.print`) | No |

### PhotoCraft

Changeable: **Yes** — Keyboard Shortcuts dialog (custom sets, import).
Source: `photocraft-cli commands --json` (menu command shortcuts) + /usr/bin/photocraft strings for tool and Select-Mask keys. Menu-command table below is complete (111). Photoshop-style keymap.
Single-key bindings (commands): X swap colors, D default colors, Q quick mask, `[` `]` brush size, `,` `.` brushes, `/` lock transparent pixels, `\` layer mask overlay.
Tool keys (STRING PARSE, PARTIAL/low reliability: only some tools show a key; others not recoverable): V Move, L Lasso group / Selection Brush, W Magic Wand, C Crop, I Eyedropper, E Eraser, T Type, H Hand, Z Zoom, J Spot Healing, S Clone Stamp, U Rectangle/shapes, K Frame. Pen/Dodge/Brush/etc. letters (B, P, O, G ...) not recovered; likely Photoshop's (from memory, unverified: P Pen, O Dodge, B Brush, G Gradient).
Select Mask workspace keys (from the binary, id+label+key order, medium reliability): O Onion Skin ⚠ P/O, V Overlay, A On Black, T On White, K Black & White, Y On Layers, F Next View, J Show Edge, P Show Original ⚠ P/O, X Hide View, M Marching Ants; also `[` `]` smaller/larger, E toggle mode.
| Key | Action | Changeable |
|---|---|---|
| `Cmd+N` | New… (`file.new`) | Yes |
| `Cmd+W` | Close (`file.close`) | Yes |
| `Cmd+Z` | Undo (`edit.undo`) | Yes |
| `Cmd+Shift+Z` | Redo (`edit.redo`) | Yes |
| `Shift+F5` | Fill… (`edit.fill`) | Yes |
| `Cmd+A` | All (`select.all`) | Yes |
| `Cmd+D` | Deselect (`select.deselect`) | Yes |
| `Cmd+Shift+I` | Inverse (`select.inverse`) | Yes |
| `Cmd+Shift+N` | Layer… (`layer.new.layer`) | Yes |
| `Cmd+G` | Group Layers (`layer.groupLayers`) | Yes |
| `Cmd+]` | Bring Forward (`layer.arrange.bringForward`) | Yes |
| `Cmd+[` | Send Backward (`layer.arrange.sendBackward`) | Yes |
| `Cmd+Shift+]` | Bring to Front (`layer.arrange.bringToFront`) | Yes |
| `Cmd+Shift+[` | Send to Back (`layer.arrange.sendToBack`) | Yes |
| `Cmd+Alt+G` | Create Clipping Mask (`layer.createClippingMask`) | Yes |
| `Cmd+Shift+U` | Desaturate (`image.adjustments.desaturate`) | Yes |
| `X` | Switch Foreground and Background Colors (`tools.swapColors`) | Yes |
| `D` | Default Foreground and Background Colors (`tools.defaultColors`) | Yes |
| `Cmd+L` | Levels… (`image.adjustments.levels`) | Yes |
| `Cmd+M` | Curves… (`image.adjustments.curves`) | Yes |
| `Cmd+U` | Hue/Saturation… (`image.adjustments.hueSaturation`) | Yes |
| `Cmd+B` | Color Balance… (`image.adjustments.colorBalance`) | Yes |
| `Cmd+Alt+Shift+B` | Black & White… (`image.adjustments.blackWhite`) | Yes |
| `Cmd+I` | Invert (`image.adjustments.invert`) | Yes |
| `Cmd+Alt+F` | Last Filter (`filter.lastFilter`) | Yes |
| `Cmd+Shift+.` | Increase Type Size (`type.increaseSize`) | Yes |
| `Cmd+Shift+,` | Decrease Type Size (`type.decreaseSize`) | Yes |
| `Cmd+Alt+Shift+.` | Increase Type Size by 10 (`type.increaseSizeMore`) | Yes |
| `Cmd+Alt+Shift+,` | Decrease Type Size by 10 (`type.decreaseSizeMore`) | Yes |
| `Cmd+Enter` | Make Selection from Path (`path.toSelection`) | Yes |
| `Cmd+Shift+Enter` | Add Path to Selection (`path.addToSelection`) | Yes |
| `Cmd+Alt+Enter` | Subtract Path from Selection (`path.subtractFromSelection`) | Yes |
| `Cmd+Alt+Shift+Enter` | Intersect Path with Selection (`path.intersectWithSelection`) | Yes |
| `Cmd+X` | Cut (`edit.cut`) | Yes |
| `Cmd+C` | Copy (`edit.copy`) | Yes |
| `Cmd+Shift+C` | Copy Merged (`edit.copyMerged`) | Yes |
| `Cmd+V` | Paste (`edit.paste`) | Yes |
| `Cmd+Shift+V` | Paste in Place (`edit.pasteSpecial.pasteInPlace`) | Yes |
| `Cmd+J` | Layer Via Copy (`layer.new.layerViaCopy`) | Yes |
| `Cmd+Shift+J` | Layer Via Cut (`layer.new.layerViaCut`) | Yes |
| `Cmd+Shift+E` | Merge Visible (`layer.mergeVisible`) | Yes |
| `Cmd+Shift+L` | Auto Tone (`image.autoTone`) | Yes |
| `Cmd+Alt+Shift+L` | Auto Contrast (`image.autoContrast`) | Yes |
| `Cmd+Shift+B` | Auto Color (`image.autoColor`) | Yes |
| `Cmd+Alt+Z` | Toggle Last State (`edit.toggleLastState`) | Yes |
| `Cmd+Shift+T` | Again (`edit.transform.again`) | Yes |
| `Cmd+Alt+Shift+T` | Transform Again on a Copy (`edit.transform.againCopy`) | Yes |
| `Cmd+Shift+K` | Color Settings… (`edit.colorSettings`) | Yes |
| `Cmd+Y` | Proof Colors (`view.proofColors`) | Yes |
| `Cmd+Shift+Y` | Gamut Warning (`view.gamutWarning`) | Yes |
| `Cmd+Alt+Shift+V` | Paste Into (`edit.pasteSpecial.pasteInto`) | Yes |
| `Cmd+Shift+D` | Reselect (`select.reselect`) | Yes |
| `Cmd+Shift+G` | Ungroup Layers (`layer.ungroupLayers`) | Yes |
| `Cmd+,` | Hide Layers (`layer.hideLayers`) | Yes |
| `/` | Lock Transparent Pixels (`layer.toggleLockTransparency`) | Yes |
| `Cmd+Alt+W` | Close All (`file.closeAll`) | Yes |
| `Cmd+Alt+P` | Close Others (`file.closeOthers`) | Yes |
| `F12` | Revert (`file.revert`) | Yes |
| `Cmd+Alt+S` | Save a Copy… (`file.saveACopy`) | Yes |
| `Cmd+Alt+Shift+O` | Open As… (`file.openAs`) | Yes |
| `Cmd+Alt+Shift+I` | File Info… (`file.fileInfo`) | Yes |
| `Cmd+Alt+A` | All Layers (`select.allLayers`) | Yes |
| `Cmd+Alt+Shift+F` | Find Layers (`select.findLayers`) | Yes |
| `Cmd+E` | Merge Layers (`layer.mergeLayers`) | Yes |
| `Cmd+/` | Lock Layers… (`layer.lockLayers`) | Yes |
| `Cmd+K` | General… (`edit.preferences.general`) | Yes |
| `Cmd+Alt+Shift+K` | Keyboard Shortcuts… (`edit.keyboardShortcuts`) | Yes |
| `Cmd+Alt+Shift+M` | Menus… (`edit.menus`) | Yes |
| `Cmd+Shift+F` | Fade… (`edit.fade`) | Yes |
| `Cmd+Alt+Shift+C` | Content-Aware Scale (`edit.contentAwareScale`) | Yes |
| `Alt+Backspace` | Fill with Foreground Color (`edit.fillForeground`) | Yes |
| `Cmd+Backspace` | Fill with Background Color (`edit.fillBackground`) | Yes |
| `Alt+Shift+Backspace` | Fill with Foreground Color, Preserve Transparency (`edit.fillForegroundPreserve`) | Yes |
| `Cmd+Shift+Backspace` | Fill with Background Color, Preserve Transparency (`edit.fillBackgroundPreserve`) | Yes |
| `Cmd+Alt+Backspace` | Fill from History (`edit.fillHistory`) | Yes |
| `[` | Decrease Brush Size (`tools.decreaseBrushSize`) | Yes |
| `]` | Increase Brush Size (`tools.increaseBrushSize`) | Yes |
| `Shift+[` | Decrease Brush Hardness (`tools.decreaseBrushHardness`) | Yes |
| `Shift+]` | Increase Brush Hardness (`tools.increaseBrushHardness`) | Yes |
| `,` | Previous Brush (`tools.previousBrush`) | Yes |
| `.` | Next Brush (`tools.nextBrush`) | Yes |
| `Shift+,` | First Brush (`tools.firstBrush`) | Yes |
| `Shift+.` | Last Brush (`tools.lastBrush`) | Yes |
| `Cmd+Alt+Shift+E` | Stamp Visible (`layer.stampVisible`) | Yes |
| `Cmd+Alt+E` | Stamp Down (`layer.stampDown`) | Yes |
| `Cmd+Shift+R` | Lens Correction… (`filter.lensCorrection`) | Yes |
| `Cmd+Alt+Shift+A` | Adaptive Wide Angle… (`filter.adaptiveWideAngle`) | Yes |
| `Cmd+Shift+A` | RAW Develop Filter… (`filter.cameraRaw`) | Yes |
| `Cmd+Alt+V` | Vanishing Point… (`filter.vanishingPoint`) | Yes |
| `Q` | Edit in Quick Mask Mode (`select.editInQuickMaskMode`) | Yes |
| `Cmd+2` | Target Composite Channel (`channel.target.composite`) | Yes |
| `Cmd+\` | Target Layer Mask (`channel.target.layerMask`) | Yes |
| `Cmd+Alt+2` | Load Luminosity (`select.loadLuminosity`) | Yes |
| `Cmd+3` | Target Channel 3 (`channel.target.slot3`) | Yes |
| `Cmd+4` | Target Channel 4 (`channel.target.slot4`) | Yes |
| `Cmd+5` | Target Channel 5 (`channel.target.slot5`) | Yes |
| `Cmd+6` | Target Channel 6 (`channel.target.slot6`) | Yes |
| `Cmd+7` | Target Channel 7 (`channel.target.slot7`) | Yes |
| `Cmd+8` | Target Channel 8 (`channel.target.slot8`) | Yes |
| `Cmd+9` | Target Channel 9 (`channel.target.slot9`) | Yes |
| `Cmd+Shift+X` | Liquify… (`filter.liquify`) | Yes |
| `Cmd+Alt+Shift+S` | Save for Web (Legacy)… (`file.export.saveForWebLegacy`) | Yes |
| `Cmd+P` | Print… (`file.print`) | Yes |
| `Cmd+Alt+Shift+P` | Print One Copy (`file.printOneCopy`) | Yes |
| `Alt+]` | Select Layer Above (`layer.selectAbove`) | Yes |
| `Alt+[` | Select Layer Below (`layer.selectBelow`) | Yes |
| `Alt+.` | Select Top Layer (`layer.selectTop`) | Yes |
| `Alt+,` | Select Bottom Layer (`layer.selectBottom`) | Yes |
| `Alt+Shift+]` | Add Layer Above to Selection (`layer.addAboveToSelection`) | Yes |
| `Alt+Shift+[` | Add Layer Below to Selection (`layer.addBelowToSelection`) | Yes |
| `\` | Toggle Layer Mask Overlay (`layer.toggleMaskOverlay`) | Yes |

### VectorCraft

Changeable: **Yes** — Keyboard Shortcuts dialog (custom set, JSON).
Source: `vectorcraft-cli commands --json` (139 shortcuts; registry). Illustrator-style. Cmd = Ctrl on Linux (assumed). Tool hotkeys (V, A, P, ...) are NOT in the command registry (`tool.select` has no shortcut) and could not be recovered from the binary; in-app Help (F1) / Edit > Keyboard Shortcuts (Ctrl+Alt+Shift+K) shows them. Likely Illustrator defaults (from memory, unverified): V selection, A direct selection, P pen; O has no confirmed meaning. P as pen would be ⚠ P/O but is unverified.
Single-key commands found: D default fill/stroke, X toggle fill/stroke, `/` none, `,` last color, `.` last gradient, F screen mode, Shift+D draw mode, Shift+F presentation mode, Shift+X swap fill/stroke, Tab hide panels, Shift+Tab hide panels except tools, F1 help, F8, F12.
| Key | Action | Changeable |
|---|---|---|
| `Cmd+W` | Close (`file.close`) | Yes |
| `Cmd+Alt+Shift+U` | Switch Units (`document.switchUnits`) | Yes |
| `Cmd+Alt+R` | Change to Global Rulers (`view.globalRulers`) | Yes |
| `Cmd+Z` | Undo (`edit.undo`) | Yes |
| `Cmd+Shift+Z` | Redo (`edit.redo`) | Yes |
| `Cmd+X` | Cut (`edit.cut`) | Yes |
| `Cmd+C` | Copy (`edit.copy`) | Yes |
| `Cmd+V` | Paste (`edit.paste`) | Yes |
| `Cmd+F` | Paste in Front (`edit.pasteInFront`) | Yes |
| `Cmd+B` | Paste in Back (`edit.pasteInBack`) | Yes |
| `Cmd+Shift+V` | Paste in Place (`edit.pasteInPlace`) | Yes |
| `Cmd+Alt+Shift+V` | Paste on All Artboards (`edit.pasteOnAllArtboards`) | Yes |
| `Delete` | Clear (`edit.clear`) | Yes |
| `Cmd+Shift+S` | Save As… (`file.saveAs`) | Yes |
| `Cmd+Alt+S` | Save a Copy… (`file.saveCopy`) | Yes |
| `Cmd+Shift+N` | New from Template… (`file.newFromTemplate`) | Yes |
| `F12` | Revert (`file.revert`) | Yes |
| `Shift+D` | Drawing Mode (`view.drawMode`) | Yes |
| `Cmd+Shift+M` | Move… (`object.move`) | Yes |
| `Cmd+D` | Transform Again (`object.transformAgain`) | Yes |
| `Cmd+Shift+]` | Bring to Front (`object.arrange.bringToFront`) | Yes |
| `Cmd+]` | Bring Forward (`object.arrange.bringForward`) | Yes |
| `Cmd+[` | Send Backward (`object.arrange.sendBackward`) | Yes |
| `Cmd+Shift+[` | Send to Back (`object.arrange.sendToBack`) | Yes |
| `Cmd+G` | Group (`object.group`) | Yes |
| `Cmd+Shift+G` | Ungroup (`object.ungroup`) | Yes |
| `Cmd+2` | Selection (`object.lock`) | Yes |
| `Cmd+Alt+2` | Unlock All (`object.unlockAll`) | Yes |
| `Cmd+3` | Selection (`object.hide`) | Yes |
| `Cmd+Alt+3` | Show All (`object.showAll`) | Yes |
| `Cmd+8` | Make (`object.compoundPath.make`) | Yes |
| `Cmd+Alt+Shift+8` | Release (`object.compoundPath.release`) | Yes |
| `Cmd+7` | Make (`object.clippingMask.make`) | Yes |
| `Cmd+Alt+7` | Release (`object.clippingMask.release`) | Yes |
| `Cmd+J` | Join (`path.join`) | Yes |
| `Cmd+Alt+J` | Average… (`path.average`) | Yes |
| `Cmd+Alt+Shift+J` | Average & Join… (`path.averageJoin`) | Yes |
| `Cmd+A` | All (`select.all`) | Yes |
| `Cmd+Alt+A` | All on Active Artboard (`select.allOnArtboard`) | Yes |
| `Cmd+Shift+A` | Deselect (`select.none`) | Yes |
| `Cmd+6` | Reselect (`select.reselect`) | Yes |
| `Cmd+Alt+]` | Next Object Above (`select.nextAbove`) | Yes |
| `Cmd+Alt+[` | Next Object Below (`select.nextBelow`) | Yes |
| `Shift+X` | Swap Fill and Stroke (`paint.swap`) | Yes |
| `D` | Default Fill and Stroke (`paint.default`) | Yes |
| `X` | Toggle Fill/Stroke Focus (`paint.toggleActive`) | Yes |
| `/` | None (`paint.none`) | Yes |
| `Cmd+Alt+.` | Stroke Weight Up (`stroke.weightUp`) | Yes |
| `Cmd+Alt+,` | Stroke Weight Down (`stroke.weightDown`) | Yes |
| `Cmd+/` | Add New Fill (`appearance.addFill`) | Yes |
| `Cmd+Alt+/` | Add New Stroke (`appearance.addStroke`) | Yes |
| `Cmd+L` | New Layer… (`layer.new`) | Yes |
| `Cmd+Shift+O` | Create Outlines (`type.createOutlines`) | Yes |
| `Cmd+Alt+Shift+2` | Unselected Artwork (`object.lock.unselected`) | Yes |
| `Cmd+Alt+Shift+3` | Unselected Artwork (`object.hide.unselected`) | Yes |
| `Cmd+Alt+Shift+D` | Transform Each… (`object.transformEach`) | Yes |
| `Cmd+Alt+B` | Make (`object.blend.make`) | Yes |
| `Cmd+Alt+Shift+B` | Release (`object.blend.release`) | Yes |
| `Cmd+Alt+Shift+W` | Make with Warp… (`object.envelope.makeWithWarp`) | Yes |
| `Cmd+Alt+M` | Make with Mesh… (`object.envelope.makeWithMesh`) | Yes |
| `Cmd+Alt+C` | Make with Top Object (`object.envelope.makeWithTopObject`) | Yes |
| `Cmd+Shift+K` | Color Settings… (`edit.colorSettings`) | Yes |
| `Cmd+Alt+Shift+Y` | Overprint Preview (`view.overprintPreview`) | Yes |
| `Cmd+Alt+V` | Paste without Formatting (`edit.pasteWithoutFormatting`) | Yes |
| `Cmd+Shift+.` | Increase Font Size (`type.size.increase`) | Yes |
| `Cmd+Shift+,` | Decrease Font Size (`type.size.decrease`) | Yes |
| `Cmd+Alt+Shift+.` | Increase Font Size by Five Steps (`type.size.increaseByFive`) | Yes |
| `Cmd+Alt+Shift+,` | Decrease Font Size by Five Steps (`type.size.decreaseByFive`) | Yes |
| `Cmd+Alt+Q` | Reset Tracking and Kerning (`type.resetTracking`) | Yes |
| `Cmd+Shift+X` | Reset Horizontal Scale (`type.resetHorizontalScale`) | Yes |
| `Cmd+Shift+D` | Show Transparency Grid (`view.transparencyGrid`) | Yes |
| `Cmd+5` | Make Guides (`view.guides.make`) | Yes |
| `Cmd+Alt+5` | Release Guides (`view.guides.release`) | Yes |
| `Cmd+Alt+;` | Lock Guides (`view.guides.lock`) | Yes |
| `Cmd+Alt+W` | Close All (`file.closeAll`) | Yes |
| `Cmd+Alt+Shift+I` | File Info… (`file.info`) | Yes |
| `Cmd+Alt+X` | Make (`livePaint.make`) | Yes |
| `Cmd+Shift+F8` | Edit Pattern (`object.pattern.edit`) | Yes |
| `Cmd+Shift+I` | Show Perspective Grid (`perspective.grid.show`) | Yes |
| `,` | Apply Last Color (`paint.lastColor`) | Yes |
| `.` | Apply Last Gradient (`paint.lastGradient`) | Yes |
| `Cmd+Shift+P` | Place… (`file.place`) | Yes |
| `Cmd+P` | Print (`file.print`) | Yes |
| `Cmd+Alt+P` | Document Setup… (`file.documentSetup`) | Yes |
| `Cmd+N` | New… (`file.newDialog`) | Yes |
| `Cmd+Alt+N` | New Without Dialog (`file.newWithoutDialog`) | Yes |
| `Cmd+K` | Preferences… (`edit.preferences`) | Yes |
| `Cmd+Alt+Shift+K` | Keyboard Shortcuts… (`edit.keyboardShortcuts`) | Yes |
| `Cmd+I` | Check Spelling… (`ui.checkSpelling`) | Yes |
| `Cmd+Y` | Outline (`view.outline`) | Yes |
| `Cmd+Alt+Y` | Pixel Preview (`view.pixelPreview`) | Yes |
| `Cmd+Shift+Y` | Hide Text Threads (`view.textThreads`) | Yes |
| `Cmd+Alt+G` | Hide Gradient Annotator (`view.gradientAnnotator`) | Yes |
| `Cmd+Alt+I` | Show Hidden Characters (`type.hiddenCharacters`) | Yes |
| `Cmd+Shift+L` | Align left (`type.alignLeft`) | Yes |
| `Cmd+Shift+C` | Align center (`type.alignCenter`) | Yes |
| `Cmd+Shift+R` | Align right (`type.alignRight`) | Yes |
| `Cmd+Shift+J` | Justify with last line aligned left (`type.justifyLeft`) | Yes |
| `Cmd+Shift+F` | Justify all lines (`type.justifyAll`) | Yes |
| `Cmd+Alt+Shift+F` | Highlight Font Name (`type.highlightFontName`) | Yes |
| `Cmd+Alt+K` | Highlight Kerning (`type.highlightKerning`) | Yes |
| `Cmd+Shift+U` | Underline (`type.underline`) | Yes |
| `Cmd+Shift+=` | Superscript (`type.superscript`) | Yes |
| `Cmd+Alt+Shift+=` | Subscript (`type.subscript`) | Yes |
| `Cmd+Alt+Shift+C` | Toggle Line Composer (`type.lineComposer`) | Yes |
| `Cmd+Alt+Shift+H` | Hyphenate (`type.hyphenate`) | Yes |
| `Cmd+Alt+Shift+E` | Last Effect… (`effect.last`) | Yes |
| `Cmd+=` | Zoom In (`view.zoomIn`) | Yes |
| `Cmd+-` | Zoom Out (`view.zoomOut`) | Yes |
| `Cmd+0` | Fit Artboard in Window (`view.fitArtboard`) | Yes |
| `Cmd+Alt+0` | Fit All in Window (`view.fitAll`) | Yes |
| `Cmd+1` | Actual Size (`view.actualSize`) | Yes |
| `Cmd+H` | Hide Edges (`view.edges`) | Yes |
| `Cmd+Shift+H` | Hide Artboards (`view.artboards`) | Yes |
| `Cmd+Shift+W` | Hide Template (`view.template`) | Yes |
| `Cmd+R` | Show Rulers (`view.rulers`) | Yes |
| `Cmd+Shift+B` | Hide Bounding Box (`view.boundingBox`) | Yes |
| `Cmd+;` | Hide Guides (`view.guides`) | Yes |
| `Cmd+U` | Smart Guides (`view.smartGuides`) | Yes |
| `Cmd+'` | Show Grid (`view.grid`) | Yes |
| `Cmd+Shift+'` | Snap to Grid (`view.snapToGrid`) | Yes |
| `Cmd+Alt+'` | Snap to Point (`view.snapToPoint`) | Yes |
| `Shift+F` | Presentation Mode (`view.presentation`) | Yes |
| `F` | Screen Mode (`view.screenMode`) | Yes |
| `Cmd+Shift+1` | Reset Rotate View (`view.rotateReset`) | Yes |
| `Tab` | Panels (`window.dock`) | Yes |
| `Shift+Tab` | Panels Except Tools and Control (`window.panels`) | Yes |
| `Cmd+F6` | Next Document (`window.nextDocument`) | Yes |
| `Cmd+Shift+F6` | Previous Document (`window.previousDocument`) | Yes |
| `Cmd+Shift+E` | Apply Last Effect (`effect.applyLast`) | Yes |
| `Cmd+4` | Repeat Pathfinder (`pathfinder.repeat`) | Yes |
| `Cmd+Shift+/` | Search Commands… (`help.commandPalette`) | Yes |
| `F1` | VectorCraft Help… (`help.discover`) | Yes |
| `Cmd+Q` | Quit VectorCraft (`app.quit`) | Yes |
| `F8` | Symbol Options… (`ui.symbolOptions`) | Yes |
| `Cmd+Alt+L` | New Layer Options… (`ui.newLayer`) | Yes |
| `Cmd+Alt+Shift+P` | Package… (`ui.packageDialog`) | Yes |
| `Cmd+Alt+Shift+S` | Save for Web (Legacy)… (`file.saveForWeb`) | Yes |
| `Cmd+F12` | Other Script… (`ui.runScript`) | Yes |

### SolidCraft

Changeable: **No** — fixed Fusion-style defaults, no editor found.
Source: `solidcraft-cli commands` (registry, 66 shortcuts). Highest-reliability list. Single keys act as tool hotkeys (context: sketch vs. solid, so M appears twice).
⚠ P/O: `P` = Project (sketch.project) and `O` = Offset (sketch.offset) while in a sketch; pressing P then O runs Project then Offset. `Ctrl+P` = Print Drawing, `Ctrl+Alt+O` Open View in New Window, `Ctrl+O` Open.
| Key | Action | Changeable |
|---|---|---|
| `L` | Line (`sketch.line`) | No |
| `R` | 2-Point Rectangle (`sketch.rectangle.two_point`) | No |
| `C` | Center Diameter Circle (`sketch.circle.center`) | No |
| `D` | Sketch Dimension (`sketch.dimension`) | No |
| `X` | Normal/Construction (`sketch.construction`) | No |
| `W` | 3D Brush (`sketch.brush_3d`) | No |
| `Shift+W` | Erase Stroke (`sketch.erase_ink`) | No |
| `O` | Offset (`sketch.offset`) ⚠ P/O | No |
| `T` | Trim (`sketch.trim`) | No |
| `G` | Transform (`sketch.transform`) | No |
| `M` | Move/Copy Sketch Entities (`sketch.move`) | No |
| `P` | Project (`sketch.project`) ⚠ P/O | No |
| `E` | Extrude (`solid.extrude`) | No |
| `F` | Fillet (`solid.fillet`) | No |
| `H` | Hole (`solid.hole`) | No |
| `Q` | Press Pull (`solid.press_pull`) | No |
| `M` | Move/Copy (`solid.move`) | No |
| `J` | Joint (`joint.create`) | No |
| `Down` | Resize Panel Sash Down (`panel.sash.down`) | No |
| `Left` | Resize Panel Sash Left (`panel.sash.left`) | No |
| `Right` | Resize Panel Sash Right (`panel.sash.right`) | No |
| `Up` | Resize Panel Sash Up (`panel.sash.up`) | No |
| `Ctrl+I` | Isolate (`browser.isolate`) | No |
| `Ctrl+Shift+I` | Exit Isolation (`browser.unisolate`) | No |
| `Alt+Shift+E` | Expand All (`browser.expand_all`) | No |
| `Alt+Shift+C` | Collapse All (`browser.collapse_all`) | No |
| `Ctrl+Shift+A` | Toggle Assistant (`ui.assistant`) | No |
| `S` | Search Commands (`ui.palette`) | No |
| `V` | Show/Hide Selection (`ui.toggle_visibility`) | No |
| `Ctrl+Z` | Undo (`edit.undo`) | No |
| `Ctrl+Y` | Redo (`edit.redo`) | No |
| `Shift+R` | Repeat Last Command (`edit.repeat`) | No |
| `Delete` | Delete (`timeline.delete`) | No |
| `Ctrl+A` | Select All (`select.all`) | No |
| `Ctrl+N` | New Design (`file.new`) | No |
| `Ctrl+O` | Open (`doc.open`) | No |
| `Ctrl+S` | Save (`file.save`) | No |
| `Ctrl+Shift+S` | Save As (`file.save_as`) | No |
| `Ctrl+Alt+S` | Save All (`file.save_all`) | No |
| `Ctrl+B` | Print Face (`body.print_face`) | No |
| `I` | Measure (`inspect.measure`) | No |
| `A` | Appearance (`appearance.assign`) | No |
| `Ctrl+Alt+C` | Copy Look (`appearance.copy`) | No |
| `Ctrl+Alt+V` | Paste Look (`appearance.paste`) | No |
| `End` | Fit (`view.fit`) | No |
| `Home` | Home View (`view.home`) | No |
| `Ctrl+1` | Front View (`view.front`) | No |
| `Ctrl+2` | Back View (`view.back`) | No |
| `Ctrl+3` | Left View (`view.left`) | No |
| `Ctrl+4` | Right View (`view.right`) | No |
| `Ctrl+5` | Top View (`view.top`) | No |
| `Ctrl+6` | Bottom View (`view.bottom`) | No |
| `Ctrl+7` | Isometric View (`view.isometric`) | No |
| `Ctrl+Tab` | Next Tab (`view.next_tab`) | No |
| `Ctrl+Shift+Tab` | Previous Tab (`view.previous_tab`) | No |
| `Ctrl+T` | Open Another View (`tab.view.open`) | No |
| `Ctrl+Alt+O` | Open View in New Window (`tab.view.pop_out`) | No |
| `Ctrl+Alt+W` | Move View to Window (`tab.view.move_to_window`) | No |
| `F11` | Clean Window (Present) (`tab.window.clean`) | No |
| `Ctrl+Shift+T` | Reopen Closed View (`tab.view.reopen`) | No |
| `F2` | Rename View (`tab.view.rename`) | No |
| `Ctrl+P` | Print Drawing (`drawing.print`) | No |
| `R` | Render Image (`render.start`) | No |
| `Escape` | Close Render Image (`render.result.close`) | No |
| `B` | Paint Appearance (`appearance.paint`) | No |
| `I` | Pick Up Appearance (`appearance.pick_up`) | No |

## Dux apps, players, Spotify, Bitwarden, Proton VPN

P/O summary:
- rmpc: `p` = TogglePause (global); `o` is a prefix: `oo` outputs, `op` (o then p) decoders, `oI`/`oi` info, `od` downloads, `oP` partitions. ⚠ P/O
- cliamp: `p` = Playlist manager, `o` = file browser, Shift+`O` = Podcasts provider, Shift+`P` = Plex provider. ⚠ P/O
- Quiver Launcher: `O` = Options (opens the focused item's menu). ⚠ P/O
- Dux Files: P/O are not bound while "Vim keys" is off (your setting: off). They jump to a name (type-ahead). With Vim keys on, `p` = paste. ⚠ P/O (conditional)
- Dux Calendar, Dux Player, Spotify, Bitwarden, Proton VPN: nothing on P or O alone. Bitwarden: Ctrl+P = copy password (menu accelerator).

### Dux Files (dfiles)

Changeable: **No** — fixed; only the Vim-keys switch.
Source: command table embedded in `/usr/bin/dfiles` (QML `Shortcuts` singleton, read via strings/binary scan; same table feeds the F1 / ? overlay). User config `~/.config/dfiles/ui-settings.json`: `vimKeys: false`, `listTyping: "jump"`, no keymap overrides (keys are fixed in the table).
Reliability: high (from the app's own table).
Single keys with no modifier (vim keys OFF, current setting): letters A-Z = type-ahead (jump to a name or filter the folder); `/` = search; `?` = shortcuts; `Space` = preview; `Backspace` = parent folder; `Del` = trash; `Esc` = clear selection; F1 F2 F3 F4 F5 F6 F9 (below). With "Vim keys" ON (Settings toggle, off for you) letters become commands instead: `h j k l` move/open, `gg`/`G`, `gh` home, `H`/`L` back/forward, `t` new tab, `gt`/`gT` next/prev tab, `s` focus sidebar, `.` show hidden, `v` toggle item, `J`/`K` extend selection, `y` copy, `x` cut, `p` paste ⚠ P/O, `r` rename, `d` trash, `D` delete permanently, `u` undo. `o` is not bound in either mode.

| Key | Action | Changeable |
|---|---|---|
| Return / Enter | Open | No |
| Shift+Return | Open in new tab | No |
| Ctrl+Shift+Return | Open in other pane | No |
| Ctrl+Return | Open containing folder | No |
| Ctrl+Shift+O | Open with... | No |
| Ctrl+Alt+T | Open terminal here | No |
| Arrows | Move cursor | No |
| Home / End / PgUp / PgDn | Jump to start / end / page | No |
| A-Z | Type-ahead jump (or filter) | No |
| Alt+Up, Backspace | Parent folder | No |
| Alt+Home | Home folder | No |
| Alt+Left / Alt+Right | Back / Forward | No |
| Ctrl+D | Bookmark | No |
| Ctrl+L | Type a location | No |
| Ctrl+Shift+K | Jump to a visited folder | No |
| Ctrl+F, / | Search in Files | No |
| Ctrl+Shift+F | Search home folder | No |
| Alt+F | Move to search filters | No |
| Ctrl+N | New window | No |
| Ctrl+T | New tab | No |
| Ctrl+W | Close tab | No |
| Ctrl+Shift+T | Reopen closed tab | No |
| Ctrl+Tab, Ctrl+PgDn | Next tab | No |
| Ctrl+Shift+Tab, Ctrl+PgUp | Previous tab | No |
| Alt+1..9 | Go to tab N | No |
| Ctrl+Shift+PgUp / PgDn | Move tab left / right | No |
| F3 | Split view | No |
| F6 | Switch pane | No |
| F9 | Toggle sidebar | No |
| Ctrl+B | Focus sidebar | No |
| Ctrl+1 / 2 / 3 | List / Grid / Column view | No |
| Ctrl++ / Ctrl+= , Ctrl+- , Ctrl+0 | Larger / smaller / default icons | No |
| Ctrl+Wheel | Resize icons | No |
| Ctrl+Shift+S | Sort by next column | No |
| Ctrl+Shift+R | Reverse sort order | No |
| Ctrl+H | Show hidden files | No |
| Space | Preview | No |
| F4 | Open preview in large view | No |
| Shift+Space, Ctrl+Shift+Space | Preview next / previous selection | No |
| Alt+PgUp / Alt+PgDn | Scroll preview | No |
| Ctrl+Alt+Left / Right / 0 | Resize preview / reset | No |
| F5, Ctrl+R | Reload | No |
| F1, ? | Shortcuts overlay | No |
| Ctrl+, | Settings | No |
| Ctrl+A | Select all | No |
| Ctrl+Shift+A | Invert selection | No |
| Ctrl+Space | Toggle item under cursor | No |
| Shift+Click / Shift+Arrows | Select range | No |
| Ctrl+Click | Toggle one item | No |
| Esc | Clear selection | No |
| Ctrl+C / Ctrl+X / Ctrl+V | Copy / Cut / Paste | No |
| Ctrl+Shift+V | Paste as link | No |
| F2 | Rename | No |
| Del | Trash | No |
| Shift+Del | Delete permanently | No |
| Ctrl+Z | Undo | No |
| Ctrl+Shift+Z, Ctrl+Y | Redo | No |
| Ctrl+Shift+D | Duplicate | No |
| Ctrl+Shift+N | New folder | No |
| Ctrl+Alt+N | New folder with selection | No |
| Ctrl+Shift+C | Copy path | No |
| Ctrl+I, Alt+Return | Properties | No |
| Menu, Shift+F10 | Context menu | No |
| Sidebar focused: Up/Down (j/k vim), Return/Space open, Del remove bookmark/eject, F2 rename, Menu menu, Esc back to files | Sidebar | No |

### Dux Calendar (dcal)

Changeable: **No** — fixed.
Source: shortcuts overlay table embedded in `/usr/bin/dcal` (QML, read from the binary). No user config dir for dcal. Reliability: high.
Single keys with no modifier: t h l j k g d w m a s r c / ? [ ] { } Tab Enter Esc Del. None on P or O.

| Key | Action | Changeable |
|---|---|---|
| t | Go to today | No |
| h / Left | Previous day | No |
| l / Right | Next day | No |
| j / Down | Next event (next week in month view) | No |
| k / Up | Previous event (previous week in month view) | No |
| [ , PgUp | Previous day/week/month | No |
| ] , PgDn | Next day/week/month | No |
| { / } | Previous / next year | No |
| g | Go to date | No |
| Tab / Shift+Tab | Next / previous day with events | No |
| Shift+Arrows | Select days for new event (month view) | No |
| Enter | Open or create event | No |
| Esc | Clear event selection | No |
| d, Ctrl+1 | Day view | No |
| w, Ctrl+2 | Week view | No |
| m, Ctrl+3 | Month view | No |
| a, Ctrl+4 | Agenda view | No |
| Ctrl+5 | Tasks view | No |
| s | Focus or leave sidebar | No |
| (sidebar) j / k | Move through items | No |
| (sidebar) h / l | Collapse / expand section | No |
| (sidebar) Enter, Space | Toggle calendar, switch view, sync account | No |
| (sidebar) Del | Remove calendar or account | No |
| (sidebar) r | Rename calendar | No |
| (sidebar) Esc | Back to calendar | No |
| Ctrl+C / Ctrl+X / Ctrl+V | Copy / cut / paste events | No |
| Ctrl+D | Duplicate selected events | No |
| Ctrl+Shift+D | Duplicate to next day | No |
| Ctrl+A | Select all events on the day | No |
| Ctrl+Click / Shift+Click | Add to selection / range | No |
| Menu | Event actions | No |
| Del, Backspace | Delete selected events | No |
| c, Ctrl+N | Create event | No |
| / , Ctrl+F | Search | No |
| Ctrl+, | Settings | No |
| ? | Toggle this help | No |

### Dux Player (dplayer)

Changeable: **No** — fixed (README), except the two search keys.
Source: `~/Projects/dux-player/README.md` "Keyboard" section (keys "fixed") and `quickshell/Modules/MainWindow.qml`, `Common/UiConfig.qml`, `MediaSeekbar.qml`, `LyricsView.qml`, `QueueList.qml`. User config `~/.config/dplayer/ui-settings.json`: `shortcuts: {}` (no overrides; only the two search shortcuts are rebindable). Reliability: high (source). Installed binary is built from this repo.
Single keys with no modifier: Space, Left, Right, `F`, Esc, Del/Backspace (queue). None on P or O.
Also: Space/arrows/F are ignored while typing in a text field, and Space/Left/Right stay with a focused control reached by Tab.

| Key | Action | Changeable |
|---|---|---|
| Space | Play / pause | No |
| Ctrl+Space | Play / pause (works even from a text field) | No |
| Left / Right | Seek -5 s / +5 s | No |
| Ctrl+Left / Ctrl+Right | Previous / next track | No |
| F | Open or close full Now Playing view | No |
| Esc | Close the last-opened dialog/view/layer | No |
| Alt+Left / Alt+Right (Back / Forward keys, mouse side buttons) | Page back / forward | No |
| Ctrl+F (rebindable "searchPage") | Focus this page's search | Yes |
| Ctrl+Shift+F (rebindable "searchAll") | Search everything | Yes |
| Ctrl+, / Preferences key | Settings | No |
| Ctrl+A | Select all (track list, queue, search) | No |
| Seekbar focused: Left/Right = -/+5 s, PgUp/PgDn = +/-10%, Home/End = start/end | Seekbar | No |
| Lyrics view: Up/Down scroll, PgUp/PgDn page | Lyrics | No |
| Queue: Del / Backspace remove entry, Menu = context menu | Queue | No |
| Menu key, Shift+F10 | Context menu on rows/bars | No |
CLI for global keybinds: `dplayer play|next|...` (README).

### Quiver Launcher (quiver-launcher)

Changeable: **Yes** — Settings (remappable bindings).
Source: no help files in the package (`/opt/quiver-launcher/QuiverLauncher.AppImage`, Tauri; contents not extracted since that needs running it). Defaults read from the official source on GitHub, `QuiverLauncher/quiver-launcher` `apps/launcher/src/spatial.ts` (`DEFAULT_KEYS`). Your `~/.local/share/com.quiverlauncher.app/settings.json` has no key overrides, so defaults apply. (Version in that source may differ slightly from installed 4.0.0.) Reliability: medium-high.
Single keys with no modifier: `O`, `G`, Enter, Esc, Home, arrows, PgUp, PgDn.  ⚠ P/O: `O` = Options.

| Key | Action | Changeable |
|---|---|---|
| Enter | Confirm / select | Yes |
| Esc, Alt+Left, mouse back | Cancel / back | Yes |
| Alt+Right, mouse forward | Forward | Yes |
| O | Options (opens focused item's menu) ⚠ P/O | Yes |
| G | Quick action (main button of focused card/page, e.g. Get or Play) | Yes |
| Home | Back to top | Yes |
| Arrow keys | Navigate | Yes |
| PgUp / PgDn | Scroll up / down | Yes |
| Ctrl+PgUp / Ctrl+PgDn | Previous / next tab | Yes |
| Ctrl+Up / Ctrl+Down | Previous / next letter or page in library | Yes |
| Menu key | Context menu on focused item | Yes |
| Esc in dialogs | Close | Yes |
Bindings are remappable in Settings. Text fields keep their own keys. Gamepad bindings also exist.

### cliamp (~/.local/bin/cliamp v1.63.2)

Changeable: **No** — fixed (docs list no remapping; only the seek step is configurable).
Source: official docs `https://raw.githubusercontent.com/bjarneo/cliamp/main/docs/keybindings.md` (main branch; installed binary is v1.63.2, some keys may differ). In-app: `?` or Ctrl+K. `--help` has no keymap. No config.toml present (~/.config/cliamp only has log/socket), so defaults apply. Reliability: medium-high.
Single keys with no modifier are used heavily. ⚠ P/O: `p` = Playlist manager, `o` = file browser, `O` = Podcasts provider, `P` = Plex provider.

| Key | Action | Changeable |
|---|---|---|
| Space | Play / pause | No |
| s | Stop | No |
| > or . | Next track | No |
| < or , | Previous track | No |
| Left / Right | Seek -/+5 s | No |
| Shift+Left/Right | Seek -/+30 s | No |
| N then j | Seek to N*10 % | No |
| + / - | Volume up / down | No |
| ] / [ | Speed +/-0.25x (lyrics: timing offset) | No |
| m | Mono | No |
| Ctrl+J | Jump to time | No |
| Tab / Shift+Tab | Cycle controls | No |
| j k / Up Down | Move cursor | No |
| PgUp/PgDn, Ctrl+U/Ctrl+D | Page | No |
| Home End / g G | Top / bottom | No |
| Shift+Up/Down | Move track in playlist | No |
| Ctrl+O | Reverse playlist order | No |
| h l | Adjust focused setting | No |
| Enter | Play selected | No |
| / | Filter playlist | No |
| Ctrl+X | Expand/collapse playlist | No |
| Ctrl+Z | Undo playlist change | No |
| o | Open file browser ⚠ P/O | No |
| b, Esc | Back to provider | No |
| e / Alt+E | EQ preset next / previous | No |
| t | Theme picker | No |
| v / Ctrl+V / V | Visualizer cycle / pick / fullscreen | No |
| Ctrl+H | Toggle album headers | No |
| Ctrl+G | Toggle hint bar | No |
| Ctrl+B | Toggle settings pane | No |
| f | Toggle favourite | No |
| * then 0-5 | Rate (Navidrome) | No |
| Ctrl+F | Search in provider (or YouTube) | No |
| u | Load URL | No |
| d | Audio device picker | No |
| y | Lyrics; r retries lookup | No |
| i | Item info | No |
| Ctrl+I | Metadata panel | No |
| Ctrl+S | Save track to downloads | No |
| w | Write track to local playlist | No |
| N | Provider browser | No |
| L / R / O / S / P / J / E / Y / C / X / M / Q / T / I / K / U / B | Open provider: Local / Radio / Podcasts ⚠ / Spotify / Plex ⚠ / Jellyfin / Emby / YouTube / SoundCloud / Mixcloud / NetEase / Qobuz / Tidal / iBroadcast / Bandcamp / Telegram / Audiobookshelf | No |
| a / A | Queue toggle / queue manager (c clear, x remove, d device) | No |
| F | Subscribed shows overlay | No |
| x | Remove highlighted track | No |
| p | Playlist manager ⚠ P/O (in it: `p` plays all from top / add to start in the save picker) | No |
| r | Cycle repeat | No |
| z | Toggle shuffle | No |
| q (in pickers/overlays) | Close | No |
| Ctrl+K, ? | Keymap | No |
Remote control (not keys): `cliamp toggle|next|prev|status`.

### rmpc (0.11.0)

Changeable: **Yes** — ~/.config/rmpc/config.ron keybinds.
Source: built-in default config printed by `rmpc config` (keybinds block); docs in `/usr/share/doc/rmpc/README.md`. No `~/.config/rmpc`, so these defaults apply. Key sequences (e.g. `oo`) are typed one after another. Reliability: high for these defaults (pane-specific binds, e.g. Directories/Artists/Playlists panes, are in the config's per-pane blocks and add more; not enumerated here).
⚠ P/O: `p` = TogglePause; `o` starts sequences: `oo` Outputs, `op` Decoders, `oI` current song info, `oi` info of selected item, `od` Downloads, `oP` Partition.

| Key | Action | Changeable |
|---|---|---|
| q | Quit | Yes |
| ? | Help | Yes |
| : | Command mode | Yes |
| oI | Current song info ⚠ P/O | Yes |
| oo | Show outputs ⚠ P/O | Yes |
| op | Show decoders ⚠ P/O | Yes |
| od | Show downloads | Yes |
| oP | Partition | Yes |
| z / x / c / v | Toggle repeat / random / consume / single | Yes |
| p | Toggle pause ⚠ P/O | Yes |
| s | Stop | Yes |
| > / < | Next / previous track | Yes |
| f / b | Seek forward / back | Yes |
| . / , | Volume up / down | Yes |
| Tab, gt / Shift+Tab, gT | Next / previous tab | Yes |
| 1-7 | Tabs Queue, Directories, Artists, Album Artists, Albums, Playlists, Search | Yes |
| Ctrl+u / Ctrl+U | Update / Rescan database | Yes |
| R | Add random | Yes |
| Ctrl+c, Esc | Close | Yes |
| Enter | Confirm | Yes |
| k j h l / arrows | Up Down Left Right | Yes |
| Ctrl+w k/j/h/l, Ctrl+arrows | Move between panes | Yes |
| K / J | Move item up / down | Yes |
| Ctrl+u / Ctrl+d | Half page up / down | Yes |
| Ctrl+b, PgUp / Ctrl+f, PgDn | Page up / down | Yes |
| gg / G | Top / bottom | Yes |
| Space | Select | Yes |
| Ctrl+Space | Invert selection | Yes |
| / | Search | Yes |
| n / N | Next / previous result | Yes |
| a / A | Add / add all | Yes |
| D | Delete (from playlist / dir) | Yes |
| Ctrl+r | Rename | Yes |
| i | Focus input | Yes |
| oi | Show info of item ⚠ P/O | Yes |
| Ctrl+z | Context menu | Yes |
| Ctrl+s s / Ctrl+s a | Save queue (selected / all) | Yes |
| r | Rate | Yes |
| Queue pane: d delete, D delete all, Enter play, C jump to current, X shuffle | Queue | Yes |

### Spotify (flatpak com.spotify.Client)

Changeable: **No** — fixed.
Source: official Spotify support page `https://support.spotify.com/us/article/keyboard-shortcuts/` (fetched). The flatpak has no shortcut file (`~/.var/app/com.spotify.Client/config` has no keymap). The page lists the Windows/Mac set; the Linux desktop client uses the Windows (Ctrl) variants (from memory, unverified). The page is partial ("including, but not limited to"); in-app Ctrl+/ shows the full list. Reliability: medium.
Single keys with no modifier: Space (play/pause), M (mute), arrow keys in lists. No P or O.

| Key | Action | Changeable |
|---|---|---|
| Space | Play / pause | No |
| M | Mute / unmute | No |
| Ctrl+K | Open search | No |
| Ctrl+L | Go to search (Windows/Linux) | No |
| Ctrl+/ or Ctrl+? | Help (shortcut list) | No |
| Alt+Shift+B | Like / dislike song | No |
| Alt+Shift+F6 | Log out | No |
| Ctrl+A | Select all | No |
| Ctrl+F | Filter | No |
| Ctrl+S | Shuffle (Windows/Linux) | No |
| Ctrl+R | Repeat (Windows/Linux) | No |
| Alt+Shift+0 / 1 / 2 / 3 / 4 / 5 | Library / Playlists / Podcasts / Artists / Albums / Audiobooks | No |
| Alt+Shift+H | Home | No |
| Ctrl+, | Preferences | No |
| Alt+Shift+J | Now Playing | No |
| Alt+Shift+S | Liked Songs | No |
| Alt+Shift+M | Made For You | No |
| Alt+Shift+N | New Releases | No |
| Alt+Shift+C | Charts | No |
| Alt+Shift+Q | Queue | No |
| Alt+J | Open context menu | No |
| Alt+Shift+R | Toggle Now Playing sidebar | No |
| Alt+Shift+L | Toggle Your Library sidebar | No |
| Up / Down arrow | Previous / next (as the page lists it; list navigation) | No |
| Left / Right arrow | Add to library / add to queue (as the page lists it) | No |
| Ctrl+Left / Ctrl+Right, Ctrl+Up / Ctrl+Down | Previous/next track, volume (from memory, unverified; not on the fetched page) | No |

### Bitwarden desktop (bitwarden-desktop 2026.3.1)

Changeable: **No** — fixed, except the Autotype hotkey (Settings).
Source: `/usr/lib/bitwarden/app.asar` `main.js` (menu accelerators, read by extracting a copy). Renderer (Angular) code has no extra global hotkeys beyond Enter/Esc/Tab handlers. Config `~/.config/Bitwarden` has no keymap. The Electron role items below carry Electron defaults (from memory, unverified). Reliability: high for the accelerators; medium for role defaults. No single-key shortcuts. Autotype global hotkey default: Ctrl+Alt+B (setting, may be off). Ctrl+P = copy password (not O/P letter alone).

| Key | Action | Changeable |
|---|---|---|
| Ctrl+N | Add new login | No |
| Ctrl+Shift+L / C / I / S / K | New: login (item type menu) / card / identity / secure note / SSH key | No |
| Ctrl+F | Search vault | No |
| Ctrl+G | Generator | No |
| Ctrl+= / Ctrl+- / Ctrl+0 | Zoom in / out / reset | No |
| Ctrl+, | Settings | No |
| Ctrl+L | Lock all vaults | No |
| Ctrl+U | Copy username | No |
| Ctrl+P | Copy password | No |
| Ctrl+T | Copy verification code (TOTP) | No |
| Ctrl+Shift+M | Hide to tray | No |
| Ctrl+Shift+T | Always on top | No |
| Ctrl+Z / Ctrl+Shift+Z / Ctrl+X / Ctrl+C / Ctrl+V / Ctrl+A | Edit roles | No |
| F11 | Toggle fullscreen (Electron role, from memory) | No |
| Ctrl+Shift+R | Force reload (Electron role, from memory) | No |
| Ctrl+Shift+I | Toggle dev tools (Electron role, from memory; clashes in name with New identity item) | No |
| Ctrl+M / Ctrl+W / Ctrl+Q | Minimize / close / quit (Electron roles, from memory) | No |
| Ctrl+Alt+B | Autotype global shortcut (default; Bitwarden setting) | Yes |

### Proton VPN (protonvpn-app 4.20.0, GTK4 Python)

Changeable: **No** — fixed.
Source: package `proton-vpn-gtk-app` files under `/usr/lib/python3.14/site-packages/proton/vpn/app/gtk` (`widgets/main/main_window.py` `add_keyboard_shortcut`, `widgets/vpn/vpn_widget.py`; grep for accelerators/key controllers across all .py/.ui). Reliability: high that this is the only app-defined shortcut; GTK default widget keys (Tab, Enter, Esc in dialogs, Ctrl+A/C/V in entries) also apply (from memory).
No single-key shortcuts, no P or O.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+F | Focus the server search box | No |

## Desktop apps

Legend: "⚠ P/O" = binding on P or O (alone, as a chord, or as P-then-O sequence).

### Files (Nautilus 51.2)

Changeable: **No** — fixed (GNOME apps have no shortcut editor).
Source: /usr/bin/nautilus embedded shortcuts-dialog.ui (read with `strings`). No user overrides.
Important: typing any letter/digit with no modifier starts type-ahead search in the current folder (so P or O alone just starts a search). `/` opens location bar at root, `~` at home.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+O or Enter | Open | No |
| Ctrl+Enter | Open in new tab | No |
| Shift+Enter | Open in new window | No |
| Alt+Ctrl+O | Open item location (search/recent only) ⚠ P/O | No |
| Alt+Down | Open with default app / go down | No |
| Ctrl+. | Open current dir in console | No |
| Shift+F10 | Context menu | No |
| Ctrl+Shift+N | New folder | No |
| Ctrl+X / Ctrl+C / Ctrl+V | Cut / copy / paste | No |
| F2 | Rename | No |
| Delete / Shift+Delete | Trash / delete permanently | No |
| Ctrl+M / Ctrl+Shift+M | Create link to copied / selected item | No |
| Ctrl+I or Alt+Enter | Properties | No |
| Ctrl+D | Bookmark location | No |
| Ctrl++ / Ctrl+- / Ctrl+0 | Zoom in / out / reset | No |
| Ctrl+1 / Ctrl+2 | List view / grid view | No |
| F5 or Ctrl+R | Refresh | No |
| Ctrl+H | Show/hide hidden files | No |
| F9 (win.toggle-sidebar, key not in dialog; from memory, unverified) | Toggle sidebar | No |
| Ctrl+A / Shift+Ctrl+I / Ctrl+S | Select all / invert / select matching | No |
| Alt+Left / Alt+Right | Back / forward | No |
| Alt+Up / Alt+Down / Alt+Home | Parent / child / home | No |
| Ctrl+L | Enter location | No |
| / and ~ | Location bar with / or ~ | No |
| Ctrl+F / Ctrl+Shift+F | Search current folder / search everywhere | No |
| Ctrl+T (action win.new-tab, key from memory, unverified) / Ctrl+N | New tab / new window | No |
| Ctrl+W | Close tab/window | No |
| Ctrl+PgUp / Ctrl+PgDn | Prev / next tab | No |
| Alt+1..9 | Go to tab (dialog says "Alt+0...8") | No |
| Ctrl+Shift+T | Restore closed tab (from memory) | No |
| Ctrl+, | Preferences | No |
| Ctrl+? | Shortcuts window | No |
| F1 | Help | No |
| Ctrl+Q | Quit | No |
| Left/Right arrows | Expand/collapse folder (tree/list) | No |

### Thunderbird 161.0

Changeable: **No** — fixed (only with an add-on).
Source: /usr/lib/thunderbird/omni.ja, messenger.xhtml `mailKeys` keyset + menubar.ftl/messenger.ftl (key letters). No user overrides read. Single-key shortcuts act in the message list/folder pane (not while typing in a text field). Compose-window keys below the table are from memory.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+N or Ctrl+M | New message | No |
| R | Mark thread as read | No |
| Ctrl+R / Ctrl+Shift+R | Reply / reply all | No |
| Ctrl+Shift+L | Reply to list | No |
| Ctrl+L | Forward | No |
| Ctrl+E | Edit as new | No |
| Ctrl+O | Open message in new window ⚠ P/O | No |
| Ctrl+Shift+O | Open conversation ⚠ P/O | No |
| Ctrl+P | Print ⚠ P/O | No |
| **P** | **Go to previous unread message** ⚠ P/O | No |
| N | Next unread message | No |
| F | Next message | No |
| B | Previous message | No |
| T | Next unread thread | No |
| M | Toggle read/unread | No |
| S | Toggle star (flag) (key listed as "S", Shift variant in source) | No |
| J / Shift+J | Mark as junk / not junk | No |
| A | Archive | No |
| C / Shift+C | Mark all read by date / mark all read | No |
| Ctrl+Shift+A | Select thread | No |
| W / K / Shift+K | Watch thread / ignore thread / ignore subthread | No |
| Ctrl+Shift+M | Move to folder again | No |
| Delete / Shift+Delete | Delete / delete permanently | No |
| F2 | Rename folder | No |
| * / \ | Expand / collapse all threads | No |
| [ / ] | Go back / forward in message history | No |
| Alt+Home | Start page | No |
| F5 / F9 | Get new messages | No |
| Shift+F5 / Shift+F9 | Get messages for all accounts | No |
| Ctrl+K | Focus quick search | No |
| Ctrl+F / Ctrl+G / Ctrl+Shift+G / F3 / Shift+F3 | Find in message / next / previous | No |
| F8 | Toggle message pane | No |
| F6 / Ctrl+F6 / Shift+F6 / Ctrl+Tab | Switch pane focus | No |
| Ctrl++ / Ctrl+- / Ctrl+0 | Zoom | No |
| Ctrl+U | View source | No |
| Ctrl+Shift+T | Reopen closed tab | No |
| Ctrl+W / Ctrl+F4 | Close tab/window | No |
| Ctrl+Q | Quit | No |
| Compose (from memory, unverified): Ctrl+Enter send, Ctrl+Shift+Enter send later, Ctrl+K? no: Ctrl+Shift+K / Ctrl+Shift+E attach/address are unverified | | No |

### Bambu Studio 2.9.2.65 (flatpak)

Changeable: **No** — fixed.
Source: upstream src/slic3r/GUI/KBShortcutsDialog.cpp (github bambulab/BambuStudio master), cross-checked against strings in the installed binary (Shift+E, Shift+D, Gizmo FDM paint-on seam etc. present). Ctrl = Ctrl on Linux. No user overrides found in ~/.var/app/com.bambulab.BambuStudio/config.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+N | New project | No |
| Ctrl+O | Open project ⚠ P/O | No |
| Ctrl+S / Ctrl+Shift+S | Save / save as | No |
| Ctrl+I | Import STL/STEP/3MF/OBJ/AMF | No |
| Ctrl+G | Export plate sliced file | No |
| Ctrl+Shift+G | Print plate | No |
| Ctrl+R | Slice plate | No |
| Ctrl+X / C / V | Cut / copy / paste | No |
| Ctrl+P | Preferences ⚠ P/O | No |
| Ctrl+Shift+M | 3Dconnexion settings | No |
| Ctrl+Tab | Switch tab page | No |
| Delete | Delete selected | No |
| Shift+? | Show shortcuts list | No |
| A | Arrange all objects | No |
| Shift+A | Arrange objects on selected plates | No |
| Shift+R | Auto-orient | No |
| Shift+Tab | Collapse/expand sidebar | No |
| Z | Camera: fit to scene/selection | No |
| M | Gizmo move | No |
| S | Gizmo scale | No |
| R | Gizmo rotate | No |
| C | Gizmo cut | No |
| F | Gizmo place face on bed | No |
| L | Gizmo SLA support points (also: one-layer mode in Preview) | No |
| **P** | **Gizmo FDM paint-on seam** ⚠ P/O | No |
| Esc | Deselect all | No |
| 1-9 | Set filament for object/part | No |
| Arrow keys | Move selection 10 mm (Shift+arrow = 1 mm; Ctrl+arrow = camera-space move) | No |
| Ctrl+0..7 | Camera view: default, top, bottom, front, behind, left, right, isometric | No |
| Ctrl+W | Reset window layout | No |
| Ctrl+E / Shift+E | Show labels by layer / by object | No |
| Ctrl+L | Show overhang | No |
| Ctrl+A | Select all | No |
| Ctrl+Shift+D | Delete all | No |
| Ctrl+Z / Ctrl+Shift+Z or Ctrl+Y | Undo / redo | No |
| Ctrl+K | Clone selected (object list) | No |
| Space | Rename selected in object list | No |
| Alt+Left mouse | Select a part; Ctrl+Left = multi-select; Shift+Left drag = rectangle select | No |
| Preview: arrows move slider thumbs, L one-layer mode, Shift/Ctrl+arrow or wheel = 5x faster | | No |

### FreeCAD 26.3 (profile v1-1)

Changeable: **Yes** — Tools → Customize → Keyboard.
Source: upstream FreeCAD main source (src/Gui/Command*.cpp, src/Mod/*/ sAccel / "Accel") extracted with a script; label pairing in Mod entries is heuristic, key strings are exact. User overrides: ~/.config/FreeCAD/v1-1/user.cfg Shortcut group is empty (no overrides). Two-key entries are SEQUENCES: press first key, then the second (e.g. V then O).

General / View
| Key | Action | Changeable |
|---|---|---|
| Ctrl+N / Ctrl+O / Ctrl+S / Ctrl+Shift+S | New / open / save / save as | Yes |
| Ctrl+Alt+Shift+S | Save a copy | Yes |
| Ctrl+Shift+I / Ctrl+E | Import / export | Yes |
| Ctrl+P | Print ⚠ P/O | Yes |
| Ctrl+Q | Exit | Yes |
| Ctrl+Z / Ctrl+Shift+Z or Ctrl+Y / Ctrl+X/C/V | Undo / redo / cut/copy/paste | Yes |
| Ctrl+A / Delete | Select all / delete | Yes |
| Ctrl+R (QKeySequence::Refresh) / Ctrl+Shift+R | Recompute | Yes |
| Alt+Enter | Properties | Yes |
| Ctrl+, | Preferences | Yes |
| F1 | Help; Shift+F1 What's this | Yes |
| Ctrl+F6 | Execute macro | Yes |
| Space | Toggle visibility of selection | Yes |
| 0 / 1 / 2 / 3 / 4 / 5 / 6 | View: isometric / front / top / right / rear / bottom / left | Yes |
| Home | Home view; End recall working view; Shift+End store working view | Yes |
| Shift+Left / Shift+Right | Rotate view left/right | Yes |
| V,F / V,S | Fit all / fit selection | Yes |
| **V,O** | **Orthographic view** ⚠ P/O | Yes |
| **V,P** | **Perspective view** ⚠ P/O | Yes |
| V,T | Toggle transparency | Yes |
| V,D / V,U | Docked / undocked | Yes |
| A,C | Toggle axis cross | Yes |
| Shift+F | Freeze display | Yes |
| F11 / Alt+F11 | Fullscreen | Yes |
| Esc | Toggle navigation/edit mode | Yes |
| Ctrl+B / Shift+B / Shift+E | Box zoom / box selection / box element selection | Yes |
| T,G | Go to selection | Yes |
| S,B / S,F | Selection back / forward | Yes |
| S,G / S,D | Go to linked object / deepest linked | Yes |
| G,G | Clarify selection | Yes |
| T,1..5 / T,D / T,T | Sync view/selection/placement, preselection, record selection, drag, bypass overlay | Yes |
| Ctrl+Left/Right/Up/Down | Toggle left/right/top/bottom panels; Ctrl+0 bottom panels | Yes |
| Ctrl+Shift+P | Send to Python console ⚠ P/O | Yes |
| Ctrl+Tab / Ctrl+F4 / Ctrl+W (close) | Next window / close | Yes |

Part: X,S vertex / E,S edge / F,S face selection filter, C,S clear filter.
Draft (sequences): L,I or P,L line; A,R arc; A,T arc 3pts; C,I circle; E,L ellipse; R,E rectangle; **P,G polygon** ⚠; B,Z bezier; B,S b-spline; D,I dimension; T,E text; H,A hatch; M,V move; R,O rotate; S,C scale; M,I mirror; O,S offset; C,L clone; D,N downgrade; U,P upgrade; J,O join; S,P split; T,R trim/extend; S,H stretch; G,R grid; W,P select plane; C,M or Shift+Space construction mode; Shift+S snap toggle; V,A shape 2D view; D,E edit.
Sketcher (sequences/single keys): G,L line; G,M polyline; G,A arc; G,C circle; G,R rectangle; G,V centered rectangle; G,O rounded rect ⚠(O); **G,P,n polygon (3-8)** ⚠; G,S slot; G,B,B b-spline; G,F,F fillet; G,T trim; G,Q extend; G,X external geometry; G,Y point; G,N toggle construction; Q,P align view; Q,S section view; Single keys: H horizontal, V vertical, **P parallel** ⚠, N perpendicular, T tangent, **O point-on-object** ⚠, E equal, S symmetric, R radius/diameter, D dimension, L horizontal dim, I vertical dim, A horiz/vert, W move/array; K,x constraint dims (K,D distance, K,R radius, K,**O** diameter ⚠, K,A angle, K,L lock, K,B block, K,S radius/diameter, K,X toggle reference, K,Z toggle constraints); Z,x edit ops (Z,M move, Z,C copy, Z,L clone, Z,S mirror, Z,A rectangular array, Z,T offset, Z,**P** rotate/polar ⚠, Z,P,S scale, **Z,O select origin** ⚠, Z,H/Z,V select axes, Z,K/E/F selections, Z,I internal geometry, Z,R remove axes alignment, Z,Z virtual space).
Assembly (single letters in assembly workbench, from Assembly source): A new assembly, **P new part** ⚠, **O bill of materials** ⚠, I insert component, F fixed joint, R revolute, C cylindrical, S slider, B ball, D distance, N parallel, M perpendicular, X angle, Q rack-pinion, W screw, T gears, L belt, G toggle grounded, Y rigid group, V simulation, E exploded view, Z solve.
CAM (sequences): P,J new job; P,I inspect toolpath; **P,P post process** ⚠; **P,O post process selected** ⚠; P,S sanity check; P,V quick validate; P,T add toolbit; P,L finish loop; P,X toggle operation; P,M / P,N (job/ops).
BIM (sequences, partial): W,A wall; W,N window; D,O door; S,B slab; R,F roof; S,R stairs; B,M beam; C,O column; **P,A panel, P,C panel cut, P,S panel sheet, P,I pipe, P,F profile** ⚠; L,V level; S,I site; B,U building; M,A material; V,I new view; V,D 2D drawing; T,P page; Alt+; ' [ ] , . nudge keys; Shift+Del move to trash; I,x IFC ops; W,P,1/2/3 working plane front/top/side; 9 working plane view; Ctrl+Space clone component.
Spreadsheet: Ctrl+B/I/U bold/italic/underline, Ctrl+Shift+A alias. TechDraw: D dimension, Shift+H / Shift+V horizontal/vertical length dim. Material: Ctrl+D. Surface: Ctrl+H.

### Bottles 67.11 (flatpak)

Changeable: **No** — fixed.
Source: installed /app/share/bottles/bottles/frontend/main.py (`__create_action` accelerators) + bottles.gresource help-overlay.ui. High reliability. (Help overlay shortcut window itself is win.show-help-overlay; GTK default Ctrl+? , from memory, unverified.)

| Key | Action | Changeable |
|---|---|---|
| Ctrl+N | New bottle | No |
| Ctrl+I | Import bottle | No |
| Ctrl+J | Journal | No |
| Ctrl+, | Preferences | No |
| F1 | Documentation | No |
| Ctrl+Q or Ctrl+W | Quit | No |
No P/O single-key bindings.

### Nicotine+ (python3.14 pynicotine)

Changeable: **No** — fixed.
Source: /usr/lib/python3.14/site-packages/pynicotine/gtkgui/application.py and widgets (Accelerator(...) calls). No user keymap (config has none). Ctrl is replaced by Meta only on macOS.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+Shift+C / Ctrl+Shift+D | Connect / disconnect | No |
| Ctrl+Shift+A | Toggle away | No |
| Ctrl+Shift+W | Wishlist | No |
| Ctrl+Shift+R | Rescan shares | No |
| Ctrl+Q / Ctrl+Alt+Q | Quit / force quit | No |
| Ctrl+? or F1 | Keyboard shortcuts | No |
| **Ctrl+, or Ctrl+P** | **Preferences** ⚠ P/O | No |
| F10 / Shift+F10 | Main menu / context menu | No |
| F6 | Change focus view | No |
| Ctrl+L | Show log pane | No |
| Ctrl+Shift+T | Reopen closed tab | No |
| Ctrl+W or Ctrl+F4 | Close tab | No |
| Ctrl+Tab / Ctrl+Shift+Tab | Cycle tabs | No |
| Ctrl+1..9 or Alt+1..9 | Go to primary tab N | No |
| Ctrl+X/C/V, Ctrl+A | Cut/copy/paste/select all | No |
| Ctrl+. | Insert emoji | No |
| Ctrl+F / Ctrl+G / Ctrl+Shift+G (F3/Shift+F3) | Find / next / previous | No |
| Ctrl+R or F5 | Refresh | No |
| Ctrl+\ | Expand/collapse all rows | No |
| Ctrl+S | Save | No |
| Ctrl+Enter | Download to... | No |
| Alt+Enter | File properties | No |
| Ctrl+Shift+Enter, Shift+Enter, Ctrl+Alt+Enter | User browse: download/open actions (folder/file) | No |
| Delete | Remove selected | No |
| BackSpace | Back | No |
| **r** | Retry transfer (single key, in transfers list) | No |
| **t** | Abort transfer (single key, in transfers list) | No |
| Esc | Close dialog / hide search bar | No |
| Shift+Tab | Tab-complete previous (chat entry) | No |

### qBittorrent 5.3.1

Changeable: **No** — fixed.
Source: upstream release-5.3.1 src/gui/mainwindow.cpp, mainwindow.ui, transferlistwidget.cpp, rsswidget.cpp, searchwidget.cpp etc. (installed version matches). No shortcut overrides in ~/.config/qBittorrent/qBittorrent.conf.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+O | Add torrent file ⚠ P/O | No |
| Ctrl+Shift+O | Add torrent link (download from URL) ⚠ P/O | No |
| Ctrl+N | Create torrent | No |
| Ctrl+Q | Exit | No |
| **Alt+O** | **Options** ⚠ P/O | No |
| Ctrl+I | Statistics | No |
| Ctrl+S | Start selected | No |
| **Ctrl+P** | **Stop (pause) selected** ⚠ P/O | No |
| **Ctrl+Shift+P** | **Pause all (session)** ⚠ P/O | No |
| Ctrl+Shift+S | Resume all | No |
| Ctrl+Plus / Ctrl+Minus | Increase / decrease queue position | No |
| Ctrl+Shift+Plus / Ctrl+Shift+Minus | Top / bottom of queue | No |
| Ctrl+M | Minimize (in transfer list: Ctrl+M = force start) | No |
| Ctrl+L | Lock qBittorrent | No |
| Ctrl+R | Force recheck (transfer list) | No |
| Ctrl+F or Ctrl+E | Focus search/filter | No |
| Alt+1 / Alt+2 / Alt+3 / Alt+4 | Transfers / Search / RSS / Execution log tabs | No |
| F1 | Documentation | No |
| F2 | Rename | No |
| Delete / Shift+Delete | Remove torrent / remove with files | No |
| Enter | Open / details | No |
| Ctrl+C | Copy (peer list) | No |
No bare P or O.

### GParted 1.8.1

Changeable: **No** — fixed.
Source: upstream src/Win_GParted.cc (Gtk::AccelKey lines) + menu mnemonics (underlined letters). No config.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+R | Refresh devices | No |
| Ctrl+Z | Undo last operation | No |
| Ctrl+Enter | Apply all operations | No |
| Ctrl+Q | Quit | No |
| F1 | Help contents | No |
| Insert | New partition | No |
| Delete | Delete partition | No |
| Ctrl+C / Ctrl+V | Copy / paste partition (menu stock accelerators) | No |
| Alt+G / Alt+E / Alt+V / Alt+D / **Alt+P** / Alt+H | Menus GParted / Edit / View / Device / Partition ⚠ / Help (mnemonics) | No |
| Partition menu mnemonics (after opening it): N new, R resize/move, F format to, M mount, A/N name partition, L label ... (from source labels, `_N`ew, `_Resize/Move`, `_Format to`, `_Mount on`) | | No |

### Volume Control (pavucontrol 6.2)

Changeable: **No** — fixed.
Source: upstream pavucontrol master src/mainwindow.cc `on_key_press_event` + mainwindow.ui mnemonics (6.2 is the GTK4 version this code is from; not diffed against the installed binary).

| Key | Action | Changeable |
|---|---|---|
| Ctrl+1 .. Ctrl+5 (or numpad) | Switch tab: Playback, Recording, Output Devices, Input Devices, Configuration | No |
| Ctrl+Q or Ctrl+W | Close | No |
| Alt+P / Alt+R / Alt+O / Alt+I / Alt+C | Tab mnemonics: Playback ⚠(P) / Recording / Output Devices ⚠(O) / Input Devices / Configuration | No |
No single-key bindings.

### Kid3 3.10.2

Changeable: **Yes** — Settings → Configure Shortcuts.
Source: /usr/share/doc/HTML/en/kid3/index.docbook (handbook). Only the 11 documented defaults; Kid3 has user-editable shortcuts (Settings > Configure Shortcuts) but ~/.config/kid3rc has no Shortcut section, so defaults apply. Other Qt standard shortcuts in menus may exist but are not documented.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+O | Open files ⚠ P/O | Yes |
| Ctrl+D | Open folder | Yes |
| F5 | Reload | Yes |
| Ctrl+S | Save | Yes |
| Ctrl+Q | Quit | Yes |
| Alt+A | Select all | Yes |
| Ctrl+Shift+A | Deselect | Yes |
| Alt+Up / Alt+Down | Previous / next file | Yes |
| Ctrl+F | Find | Yes |
| Ctrl+R | Replace | Yes |
| Alt+Left / Alt+Right | Previous / next section | Yes |
| Ctrl+Shift+V | Paste from other tag | Yes |
| Ctrl+C / Ctrl+V | Copy / paste tag (tag sections) | Yes |
| Shift+Delete / Delete / Insert / F2 | Remove / delete / add / edit frame (frame table) | Yes |

### PrimeHack 1.0.9 (Dolphin-based, flatpak)

Changeable: **Yes** — Options → Hotkey Settings.
Source: ~/.var/app/io.github.shiiion.primehack/config/dolphin-emu (no Hotkeys.ini exists => defaults), upstream shiiion/dolphin HotkeyManager.cpp `LoadDefaults`, MenuBar.cpp. The user's controller mapping is a gamepad (SDL 8BitDo) in WiimoteNew.ini, no keyboard. Defaults assume the Dolphin window/emulation has focus.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+O | Open file (hotkey default and menu) ⚠ P/O | Yes |
| F10 | Play/pause | Yes |
| Esc | Stop | Yes |
| Alt+Enter | Fullscreen | Yes |
| F11 / Shift+F10 / Shift+F11 / Shift+F9 | Debug step / step over / step out / toggle breakpoint | Yes |
| F9 | Screenshot | Yes |
| F1..F8 / Shift+F1..F8 | Load / save state slot 1-8 | Yes |
| F12 / Shift+F12 | Undo load / undo save state | Yes |
| Alt+F5..F9 | Connect Wiimote 1-4 / balance board | Yes |
| Ctrl+Shift+O / Ctrl+Shift+W / Ctrl+Shift+R | GBA load / unload / reset ⚠ | Yes |
| M | GBA toggle mute | Yes |
| Numpad +/- | GBA volume; Numpad 1-4 GBA scale | Yes |
| Ctrl+F (menu Search) | Search game list | Yes |
| Ctrl+, / Preferences key | Preferences | Yes |
| Ctrl+Q / Alt+F4 | Exit | Yes |
PrimeHack-specific hotkeys (Unlock Cursor, Center Mouse, noclip, motion lock...) exist but are unbound by default (names in HotkeyManager.cpp). Controller-side: D-pad = beams/visors; Button 2 spring ball; Button 9 grapple (from WiimoteNew.ini).

### Alacritty (BUILT-IN defaults only)

Changeable: **Yes** — ~/.config/alacritty/alacritty.toml [[keyboard.bindings]].
Source: `man 5 alacritty-bindings` (installed). User overrides in ~/.config/alacritty/alacritty.toml skipped as instructed.

| Key | Action | Changeable |
|---|---|---|
| Ctrl+Shift+C / Ctrl+Shift+V | Copy / paste | Yes |
| Shift+Insert | Paste selection | Yes |
| Middle mouse | Paste selection | Yes |
| Ctrl+Shift+F / Ctrl+Shift+B | Search forward / backward | Yes |
| Ctrl+Shift+Space | Toggle vi mode | Yes |
| Ctrl+0 / Ctrl+= / Ctrl++ / Ctrl+- | Reset / increase / decrease font size | Yes |
| Shift+PageUp / PageDown / Home / End | Scroll page up/down / top / bottom | Yes |
| Ctrl+L | Clear screen (sends ^L); ClearLogNotice | Yes |
Search mode: Enter confirm, Esc / Ctrl+C cancel, Ctrl+U clear, Ctrl+W delete word, **Ctrl+P** / Ctrl+N or Up/Down history ⚠ (Ctrl+P). Enter = next match.
Vi mode keys (no modifier; only after Ctrl+Shift+Space): h j k l move, w/b/e word, W/B/E bigword, 0 $ ^ first/last/first-occupied, H/M/L top/mid/bottom, g/G top/bottom, % bracket, { } paragraph, v/V/Ctrl+V selection char/line/block, Alt+V semantic, y yank, Enter open hint, z center, f/F/t/T/;/, inline search, * # semantic search, / ? search, n/N next/prev, i or Esc leave. No binding on P or O in vi mode.

## Browsers, chat, notes, editors

### Brave Origin (Chromium-based)

Changeable: **No** — fixed; only extension shortcuts change (brave://extensions/shortcuts).
Source: (from memory, unverified) Chromium/Brave standard shortcuts. No user override config checked. Not read from /opt/brave-origin-bin.
| Key | Action | Changeable |
|---|---|---|
| Ctrl+T / Ctrl+W / Ctrl+Shift+T | new tab / close tab / reopen closed tab | No |
| Ctrl+N / Ctrl+Shift+N | new window / private window | No |
| Ctrl+L, F6 | focus address bar | No |
| Ctrl+Tab, Ctrl+Shift+Tab, Ctrl+1..9 | switch tab | No |
| Ctrl+R, F5, Ctrl+Shift+R | reload / hard reload | No |
| Alt+Left / Alt+Right | back / forward | No |
| Ctrl+F, Ctrl+G | find, next match | No |
| Ctrl+D | bookmark page | No |
| Ctrl+H, Ctrl+J | history, downloads | No |
| Ctrl+Shift+Delete | clear browsing data | No |
| Ctrl+U | view source | No |
| F12, Ctrl+Shift+I | devtools | No |
| F11 | fullscreen | No |
| Ctrl++ / Ctrl+- / Ctrl+0 | zoom | No |
| Ctrl+Shift+B | toggle bookmarks bar | No |
| Ctrl+Shift+A | tab search | No |
| Ctrl+P | print (⚠ P/O) | No |
| Ctrl+O | open file (⚠ P/O) | No |
| Ctrl+Shift+O | bookmark manager (⚠ P/O) | No |
| Ctrl+S | save page | No |
| Single-key (page-level): Space / Shift+Space | scroll page down/up | No |
| Single-key: Home / End / PgUp / PgDn / arrows | scroll | No |
| Built-in video/PDF viewer (unverified): Space play/pause, arrows seek/volume, M mute (video), F fullscreen (video) | media | No |
| Brave Reader mode, Brave Talk etc. | no single-letter shortcut known | No |

No bare P or O browser shortcut known (browser-level). Page JS (YouTube etc.) may bind P/O/K/J/L/F/M.

### Chromium

Changeable: **No** — fixed; only extension shortcuts change (chrome://extensions/shortcuts).
Source: (from memory, unverified) identical to Brave list above (same upstream). Package installed: `chromium`. No config read.
| Key | Action | Changeable |
|---|---|---|
| same as Brave table | Ctrl+P print (⚠ P/O), Ctrl+O open file (⚠ P/O), Ctrl+Shift+O bookmark manager (⚠ P/O) | No |
| Single keys | only Space/arrows/Home/End scrolling; no bare P/O | No |

### Vesktop (Discord client)

Changeable: **No** — built-in keys fixed; extra ones can be added in Settings → Keybinds.
Source: (from memory, unverified) Discord desktop shortcuts (Ctrl+/ opens the in-app list). Local files only checked: ~/.config/vesktop/settings.json has no keybinds (`winCtrlQ: false`). Vesktop own shortcuts: none found.
| Key | Action | Changeable |
|---|---|---|
| Ctrl+K | quick switcher | No |
| Ctrl+/ | show keyboard shortcuts | No |
| Alt+Up / Alt+Down | previous/next channel | No |
| Alt+Shift+Up / Down | previous/next unread channel | No |
| Ctrl+Alt+Up / Down | previous/next server | No |
| Ctrl+Alt+Shift+Up/Down | next unread server | No |
| Esc | mark channel read | No |
| Shift+Esc | mark server read | No |
| Ctrl+Shift+M | toggle mute | No |
| Ctrl+Shift+D | toggle deafen | No |
| Ctrl+E | emoji picker | No |
| Ctrl+G | GIF picker | No |
| Ctrl+U | upload file | No |
| Ctrl+I | inbox | No |
| Ctrl+P | pinned messages toggle (⚠ P/O) | No |
| Ctrl+Shift+I / Ctrl+Shift+E? | devtools (Electron, Ctrl+Shift+I) | No |
| Ctrl+F | search | No |
| Ctrl+, | user settings | No |
| Ctrl++ / Ctrl+- / Ctrl+0 | zoom | No |
| Message edit: Up (empty box) | edit last message | No |
| (any letter) | Typing any letter focuses the message box; no bare P/O binding known | No |

### Whatsie (WhatsApp Web wrapper, Qt WebEngine)

Changeable: **No** — fixed.
Source: strings of /usr/bin/whatsie (labels only; key codes are compiled in and unreadable), /usr/share/doc/whatsie/README.md (no shortcut list). WhatsApp Web keys from memory, unverified.
Whatsie (verified text): `Ctrl+,` opens Settings; `F11` or `Esc` exits full screen; `F5` reloads. Actions that exist in its menu with unknown keys: Reload, Mute sounds, Toggle theme, Zoom in, Zoom out, Reset zoom, Full screen, Settings, About, Quit, Hide to tray. A ShortcutsDialog class exists in the binary; open it in-app to read keys.
| Key | Action | Changeable |
|---|---|---|
| Ctrl+, | Whatsie settings (verified) | No |
| F5 | reload (verified from string) | No |
| F11 / Esc | full screen / exit (verified from string) | No |
| Ctrl+= / Ctrl+- / Ctrl+0 | zoom in/out/reset (guess, unverified) | No |
| Ctrl+Alt+N | WhatsApp: new chat (unverified) | No |
| Ctrl+Alt+/ | search chats (unverified) | No |
| Ctrl+Alt+Shift+F | search in chat (unverified) | No |
| Ctrl+Alt+E | archive chat (unverified) | No |
| Ctrl+Alt+Shift+M | mute chat (unverified) | No |
| Ctrl+Alt+Shift+U | mark unread (unverified) | No |
| Ctrl+Alt+Backspace | delete chat (unverified) | No |
| Ctrl+Alt+Shift+N | new group (unverified) | No |
| Ctrl+Alt+P | open profile (⚠ P/O, unverified) | No |
| Ctrl+Alt+Shift+P | pin/unpin chat (⚠ P/O, unverified) | No |
| Ctrl+Alt+Shift+] / [ | next / previous chat (unverified) | No |
| Ctrl+Alt+, | WhatsApp settings (unverified) | No |
| Esc | close open panel/chat | No |
No bare-letter shortcuts known.

### Telegram Desktop

Changeable: **Yes** — ~/.local/share/TelegramDesktop/tdata/shortcuts-custom.json.
Source: ~/.local/share/TelegramDesktop/tdata/shortcuts-default.json (verified, v7004007). Custom file shortcuts-custom.json: empty (`[]`), no overrides.
| Key | Action | Changeable |
|---|---|---|
| Ctrl+0 | Saved Messages | Yes |
| Ctrl+1 | first pinned chat / all chats | Yes |
| Ctrl+2..7 | pinned chat N / folder N-1 | Yes |
| Ctrl+8 | pinned chat 8 / last folder | Yes |
| Ctrl+9 | archive | Yes |
| Ctrl+F | search | Yes |
| Ctrl+J | contacts | Yes |
| Ctrl+L | lock Telegram | Yes |
| Ctrl+M | minimize | Yes |
| Ctrl+Q | quit | Yes |
| Ctrl+R | read chat / record voice | Yes |
| Ctrl+S | stash message | Yes |
| Ctrl+W, Ctrl+F4 | close | Yes |
| Ctrl+\ | chat menu | Yes |
| Ctrl+] | chat preview | Yes |
| Ctrl+PgUp / PgDn, Alt+Up / Down | previous/next chat | Yes |
| Ctrl+Shift+Up / Down | previous/next folder | Yes |
| Ctrl+Alt+Home / End | first/last chat | Yes |
| Ctrl+Shift+T | reopen closed window | Yes |
| Ctrl+Shift+W | close other windows | Yes |
| Media keys | play/stop/prev/next/pause | Yes |
| Unbound by default: account1-6, message send variants, silent/scheduled send, toggle webpage preview, show scheduled, archive chat, record round, rich editor, AI compose, media viewer video fullscreen | | Yes |
| Hard-coded (from memory, unverified): Ctrl+B/I/U/Shift+X/Shift+M/Shift+K/Ctrl+K formatting in input; Up edit last message; Esc close; media viewer: arrows, Space, F? | | Yes |
Bare P/O: none in default file. ⚠ P/O: none found.

### Joplin desktop

Changeable: **Yes** — Tools → Options → Keyboard Shortcuts.
Source: default keymap extracted from /usr/lib/joplin-desktop/app.asar (main-html.bundle.js), Linux (Ctrl) column. User keymap ~/.config/joplin-desktop/keymap-desktop.json: absent (no overrides).
| Key | Action | Changeable |
|---|---|---|
| Ctrl+N | new note | Yes |
| Ctrl+T | new to-do | Yes |
| Ctrl+P | Goto Anything (⚠ P/O) | Yes |
| Ctrl+Shift+P | command palette (⚠ P/O) | Yes |
| Ctrl+Shift+O | focus toolbar (⚠ P/O) | Yes |
| Ctrl+Shift+S | focus sidebar | Yes |
| Ctrl+Shift+L | focus note list | Yes |
| Ctrl+Shift+N | focus note title | Yes |
| Ctrl+Shift+B | focus note body | Yes |
| F6 | focus search | Yes |
| Ctrl+F | search in note | Yes |
| Ctrl+S | synchronize | Yes |
| Ctrl+, | preferences | Yes |
| Ctrl+E | edit in external editor | Yes |
| Ctrl+L | toggle visible panes | Yes |
| Ctrl+Alt+E | toggle editors (markdown/rich) | Yes |
| Ctrl+Alt+V | toggle editor plugin panel | Yes |
| F10 | toggle sidebar | Yes |
| F11 | toggle note list | Yes |
| Ctrl+Shift+M | toggle menu bar | Yes |
| Ctrl+M | toggle Tab moves focus | Yes |
| Ctrl+Alt+N | open note in new window | Yes |
| Ctrl+Alt+T | set tags | Yes |
| Shift+Alt+L | link to note | Yes |
| Ctrl+Alt+I | toggle AI chat | Yes |
| Ctrl+Alt+1/2/3 | switch profile | Yes |
| Ctrl+B / Ctrl+I / Ctrl+K / Ctrl+` | bold / italic / link / code | Yes |
| Ctrl+Alt+- | bulleted list | Yes |
| Ctrl+D / Shift+Ctrl+D | delete / duplicate line | Yes |
| Alt+Up / Alt+Down | swap line | Yes |
| Ctrl+[ / Ctrl+] | indent less/more | Yes |
| Ctrl+/ | toggle comment | Yes |
| Ctrl+Alt+S | sort selected lines | Yes |
| Ctrl+Shift+T | insert date/time | Yes |
| Ctrl+Shift+V / Ctrl+Shift+Alt+V | paste as text / as markdown | Yes |
| Ctrl+Z / Ctrl+Y | undo / redo | Yes |
| Ctrl+0 | zoom actual size | Yes |
| F1 | help | Yes |
| Ctrl+W / Ctrl+Q | close window / quit | Yes |
Bare P/O: none (note list: Space toggles to-do, Enter opens, Delete trashes; unverified).

### VSCodium

Changeable: **Yes** — Ctrl+K Ctrl+S / keybindings.json.
Source: no user keybindings.json (~/.config/VSCodium/User has only settings.json: no keybinds); no user extensions with keybindings (only ms-python.python globalStorage; no ~/.vscode-oss/extensions). Default keys from memory, unverified.
| Key | Action | Changeable |
|---|---|---|
| Ctrl+P | quick open file (⚠ P/O) | Yes |
| Ctrl+Shift+P, F1 | command palette (⚠ P/O) | Yes |
| Ctrl+O | open file (⚠ P/O) | Yes |
| Ctrl+K Ctrl+O | open folder (⚠ P/O chord) | Yes |
| Ctrl+Shift+O | go to symbol in file (⚠ P/O) | Yes |
| Ctrl+Alt+O? | not a default | Yes |
| Ctrl+K P | copy path of active file (⚠ P/O chord) | Yes |
| Ctrl+K O | show opened file in new window (⚠ P/O chord) | Yes |
| Ctrl+Shift+P then typed text | commands | Yes |
| Ctrl+Shift+E / F / G / D / X | explorer / search / SCM / debug / extensions | Yes |
| Ctrl+` | terminal | Yes |
| Ctrl+B | toggle sidebar | Yes |
| Ctrl+S, Ctrl+Shift+S | save, save as | Yes |
| Ctrl+W | close editor | Yes |
| Ctrl+F / Ctrl+H | find / replace | Yes |
| Ctrl+Shift+F | find in files | Yes |
| Ctrl+G | go to line | Yes |
| Ctrl+T | go to symbol in workspace | Yes |
| F12 / Alt+F12 / Shift+F12 | definition / peek / references | Yes |
| F2 | rename symbol | Yes |
| Ctrl+/ | toggle comment | Yes |
| Ctrl+D | add next occurrence | Yes |
| Alt+Up/Down | move line | Yes |
| Shift+Alt+Up/Down | copy line | Yes |
| Ctrl+Shift+K | delete line | Yes |
| Ctrl+Space | suggest | Yes |
| Ctrl+. | quick fix | Yes |
| Ctrl+\ | split editor | Yes |
| Ctrl+Tab | cycle editors | Yes |
| Ctrl+Shift+T | reopen closed editor | Yes |
| F5 / Shift+F5 / F9 / F10 / F11 | debug start/stop/breakpoint/step over/into | Yes |
| Ctrl+K Z | zen mode | Yes |
Single bare letters: none in default editor (typing text). In vim-like extensions P/O would be paste/open line; not installed.

### Steam client

Changeable: **No** — fixed, except overlay and screenshot keys (Settings → In Game).
Source: /usr/share/doc/steam/README (no key list). (from memory, unverified) Steam shortcuts.
| Key | Action | Changeable |
|---|---|---|
| Shift+Tab | open in-game overlay (default) | Yes |
| F12 | screenshot (in game) | Yes |
| F11 | fullscreen toggle in Steam window (unverified) | No |
| Ctrl+Shift+... | none known | No |
| Ctrl+F | find in library/store (unverified) | No |
| Ctrl+Alt+... | none known | No |
| Big Picture: gamepad-centric; Steam button / Guide, B back, Y search, X menu; keyboard: arrows, Enter, Esc | navigation | No |
| Ctrl+L / F5 | Overlay web browser: address bar / reload (unverified) | No |
Steam keybinds vs P/O: none known. ⚠ P/O: none known.

