# Dirty Dollar - ASSET LIBRARY (named, reusable across videos)

Every approved character, set (office / street / room), prop, animation and widget lives here with ONE name, so any later
video can reuse it by name. Rule (CLAUDE.md 3c): when the owner approves an asset, lock it in code AND add/update its row
here in the same step, then ask "save now or later?". New videos start by showing this list (reuse vs new is the owner's choice).
Status: **LOCKED** = owner approved, never change without asking. **PENDING** = built, waiting for the owner's OK.
Code lives in `.claude/skills/documentary-animator/engine/` (`cast.py`, `sets.py`, `sets_src/`, `props.py`, `anim.py`, `widgets.py`).

## Painted asset reference (owner approved 28 Nov 2026)

Use the [Part 3 painted study](experiments/part3-painted-style/review.html) as the style and workflow reference. The
[asset inventory](experiments/part3-painted-style/assets.json) maps 17 characters, 13 backgrounds, and 17 props to their
original references and painted PNGs. Check it for reusable art before generating from a new owner reference. Follow
`CLAUDE.md` §3e for approval and registration in production.

## Characters  (`engine/cast.py`, key = what you pass to Actor / person)
| Name (on screen) | Key | Look (signature traits) | From video | Status |
|---|---|---|---|---|
| The CEO | `ceo` | navy suit, gold tie, silver hair, white moustache, glasses | Ponzi | LOCKED |
| The Analyst | `analyst` | grey suit, navy tie, slick black hair, glasses | Ponzi | LOCKED |
| The Worker | `worker` | brown suit, flat hat, slick brown hair | Ponzi | LOCKED |
| The Banker | `banker` | dark suit, gold bow tie, moustache, hanky | Ponzi | LOCKED |
| The Investor | `investor` | gold suit, navy tie, black bob | Ponzi | LOCKED |
| The Saver | `saver` | navy sweater, long brown hair | Ponzi | LOCKED |
| The Grad | `grad` | grey hoodie, curly black hair | Ponzi | LOCKED |
| The Scammer | `scammer` | black open jacket, slick hair, glasses | Ponzi | LOCKED |
| The Agent | `agent` | dark suit, buzz cut | Ponzi | LOCKED |
| The Reporter | `reporter` | grey jacket, glasses (has a bun - owner does not want buns; not used in new videos) | Ponzi | LOCKED |
| The Retiree | `retiree` | brown sweater, bald, glasses | Ponzi | LOCKED |
| Charles Ponzi | `ponzi` | straw boater, pencil moustache, wing collar, cane (REAL) | Ponzi | LOCKED |
| Jensen Huang | `jensen` | black leather jacket (shiny lapels), dark rectangular glasses, thick swept GREY hair, lighter grey temples (REAL) | Nvidia Files | LOCKED (22 Nov) |
| Jensen Huang, 1993 | `jensen93` | same jacket + glasses, same grey hair (REAL) | Nvidia Files | LOCKED (22 Nov) |
| Alice Huang (alleged) | `alice` | dark bob, charcoal blazer, white shirt, gold ID lanyard, silent (REAL, always tagged "alleged") | Nvidia Files | LOCKED |
| The Inspector | `inspector` | gold hi-vis vest, lanyard, buzz cut | Nvidia Files | LOCKED |
| The Colleague | `inspector2` | gold hi-vis vest, lanyard, glasses, long brown hair | Nvidia Files | LOCKED (22 Nov) |
| The Professor | `professor` | tweed suit, bow-tie look, grey slicked hair, glasses, moustache | Nvidia Files | LOCKED (22 Nov) |
| Donald Trump | `trump` | tall light-blond swept-up hair with a front lock, light thick brows, narrow eyes, navy suit, white shirt, long blue tie, flag lapel pin (REAL, from owner's reference) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Marco Rubio | `rubio` | short dark-brown side-combed hair, high forehead, darker brows, navy suit, white shirt, red patterned tie (REAL, from owner's reference) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Howard Lutnick | `lutnick` | bald top, short grey sides, close-trimmed grey beard + moustache, wide ruddy face, wide grin, dark suit, white shirt, navy patterned tie (REAL, from owner's reference) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| The Officer (intel) | `intel` | dark grey-navy suit, white shirt, dark tie, gold-badge lanyard, short dark hair (generic; NOT the hi-vis Inspector) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| The Reporter (no bun) | `reporter2` | short brown bob, glasses, soft blue jacket, press lanyard (generic) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Colette Kress | `colette_kress` | Long light-brown hair with blonde highlights and a side part, black high-neck top, silver-toned necklace. [Nvidia Newsroom portrait](https://nvidianews.nvidia.com/bios/colette-kress) | Nvidia Files Part 3 | LOCKED |
| Harvey C. Jones | `harvey_jones` | Swept silver hair, strong brows, dark blazer and an open light-blue shirt. [Nvidia board presentation, page 9](https://s201.q4cdn.com/141608511/files/doc_presentations/2022/12/Fall-2022-Shareholder-Meetings-Presentation-%28final%29.pdf#page=9) | Nvidia Files Part 3 | LOCKED |

## Sets / places  (`engine/sets.py`, key = `get_set(name)`)
The code-drawn set library uses the real-colour night look in `CLAUDE.md` §3d. Reference-based painted backgrounds follow §3e.
| Name | Key | What it is | From video | Status |
|---|---|---|---|---|
| CEO Office (night) | `night/office` | corner office, skyline window | Ponzi | LOCKED |
| Trading Floor (night) | `night/trading` | busy trading floor | Ponzi | LOCKED |
| Desk top-down (night) | `night/desk` | hands + documents on a desk | Ponzi | LOCKED |
| Modern Street (night) | `night/street` | bank + pawn shop street | Ponzi | LOCKED |
| 1920 Street (night) | `night/street1920` | queue-at-the-door street | Ponzi | LOCKED |
| Kitchen (night) | `night/kitchen` | kitchen table, bills | Ponzi | LOCKED |
| Living Room / Kitchen / Bank / Street / Lesson (day) | `day/living` `day/kitchen` `day/bank` `day/street` `day/lesson` | lesson-part sets, day print | Ponzi | LOCKED |
| Singapore Shophouse Street (night) | `night/sg_street` | shophouse row, bay towers, blank sign frame | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| Megaspeed Office (night) | `night/megaspeed` | open office, glass server room, blank wall panel | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| 1993 Roadside Diner (night) | `night/diner93` | booth, counter, neon DINER, calendar frame | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| Singapore Italian Restaurant (night) | `night/restaurant` | candle table, arched windows, wine shelf | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| Data-Center Aisle (night) | `night/datacenter` | one-point-perspective racks + sealed crates | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| Nvidia HQ - Endeavor entrance (real-colour night) | `night/nvidia_hq` | glass HQ, lit lobby, lamps, stairs, sign wall with rough eye logo; spots walkway/stairs/sign. FIRST asset in the new real-colour night look (CLAUDE.md 3d) | Nvidia Files | LOCKED |
| White House - north front (real-colour night) | `night/white_house` | white portico + wings, lit door, lawn, drive, flag, railing, lamps; spots lawn_left / lawn_right / podium | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Oval Office (real-colour night) | `night/oval_office` | cream walls, gold drapes, 3 windows, flags, blue oval rug, desk in front (`desk` spot) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Air Force One cabin (real-colour night) | `night/af1_cabin` | cream cabin, blue seats + carpet, oval windows, wood table in front | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Commerce Dept - Hoover Building (real-colour night) | `night/commerce_hq` | limestone colonnade, lit entrance, gold seal, flags, steps | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Commerce conference room (real-colour night) | `night/commerce_room` | wall screen, window, flags, chairs, long table in front (one empty chair) | Nvidia Files Part 2 | LOCKED (23 Nov) |

## Props  (`engine/props.py` = Nvidia Files; `engine/anim.py` + `engine/widgets.py` = earlier)
| Name | Function | Notes | From video | Status |
|---|---|---|---|---|
| Megaspeed Sign | `props.sign_megaspeed` | typographic wordmark + speed lines (real colours still to verify) | Nvidia Files | LOCKED |
| Old Arcade Sign ("GAME PALACE", invented) | `props.sign_old_arcade` | dull tilted sign | Nvidia Files | LOCKED |
| AI Chip | `props.chip` | navy package, `accent` colour (gold default, `BRAND['nvidia']` green) | Nvidia Files | LOCKED |
| Certificate | `props.certificate` | "NVIDIA CLOUD PARTNER", green chip mark | Nvidia Files | LOCKED |
| Server Rack | `props.server_rack` | blinking gold lights | Nvidia Files | LOCKED |
| Sealed Crate | `props.crate` | stenciled, tape cross, glow option | Nvidia Files | LOCKED |
| Velvet Chip Display | `props.velvet_display` | pedestal, gold rope, reaching hand | Nvidia Files | LOCKED |
| Flashlight Cone | `props.flashlight` | additive light cone | Nvidia Files | LOCKED |
| Name-Tag Pair | `props.tag_pair` | two HUANG tags, crossed-out equals | Nvidia Files | LOCKED |
| Air Force One plane | `props_dc.af1_plane` | side view, white + light-blue livery, blue tail, blinking lights; for night-sky shots | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Classified Memo Folder | `props_dc.memo_folder` | manila folder, navy TOP SECRET band, pages, lift-open animation (stamp on it via `props_dc.prop_stamp`: gold + thick navy stroke) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Prop stamp (TOP SECRET / REPORTED / ONE SOURCE / NOT CONFIRMED on a prop) | `props_dc.prop_stamp` | gold stamp slam with thick navy stroke on border + letters + soft shadow; use on props/paper. `widgets.stamp` stays for full-screen stamps | Nvidia Files Part 2 | LOCKED (23 Nov, owner rule) |
| Hand Slam, Pyramid, Calendar, Flag, Map Route, Handcuffs, Newspaper, Phone Ring, Ledger, Envelope, Prison Bars, Police Car (+spotlight), Phone Screen, Coin Rain, Queue, Held item, End Screen, Outro | `anim.*` | story animations | Ponzi | LOCKED |
| Cards, counters, stamps, charts, sticky note, document, polaroid, lower third, place tag, money props | `widgets.*` | see `widgets.py` | Ponzi | LOCKED |

## Living backgrounds (`engine/ambience.py`, LOCKED by the owner 24 Nov 2026 - opt-in: a video calls `ambience.enable()`)
Small moving details drawn every frame over the set and behind the actors, on the absolute video clock (motion continues across
cuts). Per shot: `shots.wide(..., amb=[(name, {params})])` / `shots.closeup(..., amb=...)` (blurred to match); `within=(l,t,r,b)`
keeps an effect inside a window. Example placements for `night/nvidia_office` + `night/sg_street`: `videos/trillion-morning/ambience_preview.py`.
**Sounds for these effects: NOT YET MADE** (owner: after all assets are built).
| Name | Key | What it does | Status |
|---|---|---|---|
| Walking silhouettes | `silhouettes` | people behind frosted glass (`clip`, `glass`) or along a street; briefcase / glowing phone / swinging arm | LOCKED |
| Birds / Clouds / Stars / Plane / Rain | `birds` `clouds` `stars` `plane` `rain` | sky life: flapping flock, drifting clouds, twinkle, blinking plane, rain streaks | LOCKED |
| Cars | `cars` | dark car bodies with headlights + road light pool, both directions (no taillights: orange = losses only) | LOCKED |
| Window lights / Moths / Flag | `window_lights` `moths` `flag` | windows switching on and off, moths at lamps, waving cloth | LOCKED |
| Live screen / Ticker | `screen` (`chart` `code` `mail`, `bg`) `ticker` | live monitors and wall screens; scrolling stock ticker (orange + down arrow for losses only) | LOCKED |
| Clock / Steam / Blinds / Phone blink / Papers | `clock` `steam` `blinds` `phone_blink` `papers` | office and room life | LOCKED |
| Server LEDs / Fan | `leds` `fan` | data-centre life | LOCKED |
| Dust / Flashes / Gold dust / Loss flicker | `dust` `flashes` `gold_dust` `loss_flicker` | mood: tension, press, big money, losses | LOCKED |

## Added for "The $1.7 Trillion Morning" (24 Nov 2026) - LOCKED by the owner 24 Nov 2026 (preview: `videos/trillion-morning/assets_preview.py`)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Dario Amodei | cast `dario` | curly dark-brown hair, glasses, dark blazer, open collar, Anthropic chest badge (REAL) | LOCKED |
| Daniela Amodei | cast `daniela` | long brown hair, dark blazer, Anthropic chest badge (REAL; no public reference photo yet - refresh when the owner sends one) | LOCKED |
| Sam Altman | cast `altman` | short brown side-swept hair, dark crewneck sweater, OpenAI chest badge (REAL) | LOCKED |
| The Second Trader | cast `trader2` | trader variant: curly black hair, navy jacket, gold lanyard | LOCKED |
| Company chest badge | kit spec `chest='anthropic' / 'openai' / 'nasdaq'` | rough company mark on the left chest (owner: main characters carry their company logo) | LOCKED |
| Rough company marks | `logos.anthropic / openai / nasdaq`, `logos.badge` | drawn fresh in real brand colours (rule 3b) | LOCKED |
| Nasdaq MarketSite, Times Square (real-colour night) | set `night/nasdaq_tower` | curved blue screen tower, billboards, pavement, crosswalk, lamps | LOCKED |
| Nasdaq studio + bell podium (real-colour night) | set `night/nasdaq_studio` | blue video wall, ticker band, podium in FRONT of actors (`podium` spot) | LOCKED |
| OpenAI HQ, San Francisco (real-colour night) | set `night/openai_hq` | glass-and-concrete office (shape approximate), black OpenAI sign high on the top of the building (owner, 25 Nov), lit entrance, palms, lamps | LOCKED |
| Price tag | `props_ipo.price_tag` | gold tag, old price crossed in orange, new price slides in | LOCKED |
| The List | `props_ipo.investor_list` | gold-edged allocation list, blurred names, rolls shut | LOCKED |
| Share certificate | `props_ipo.share_certificate` | ivory + gold border, Anthropic mark, self-writing signature | LOCKED |
| App icon (Sora) | `props_ipo.app_icon` | black icon with the rough OpenAI mark, greys out | LOCKED |
| Opening bell | `props_ipo.bell` | gold bell swinging with ring lines | LOCKED |
| Index-fund box + conveyor | `props_ipo.fund_box`, `props_ipo.conveyor` | arm pops out and grabs an ANT share | LOCKED |
| Subscribe button (end of video) | `props_ipo.subscribe_button` | navy pill + gold bell, cursor click -> SUBSCRIBED (replaces the old logo outro) | LOCKED |
| Fade chapter card | `widgets.chapter_fade(c, n, title, u)` | scene dims, chapter fades in/out over moving picture (old `chapter_card` stays LOCKED) | LOCKED |

## Brand colours of real companies (CLAUDE.md 3b)
| Company | Colours | Verified from |
|---|---|---|
| Nvidia | green `#76B900`, dark grey `#1E1E1E`, white | Nvidia logo & brand usage page |
| Anthropic | dark `#141413`, ivory `#FAF9F5`, orange `#D97757` | Anthropic brand-guidelines file (anthropics/skills, via mirrors) |
| OpenAI | black / white only | openai.com/brand ("don't add any colors to the Blossom") |
| Nasdaq | Nasdaq Blue `#0092BC` (PMS 313 C) | brand-guideline summary (official PDF not public) |
| Megaspeed | NOT YET VERIFIED | - |


---
# IMPORTED from the codex repo (22 Nov 2026) - USE ONLY WHEN THE STORY NEEDS THEM
Owner rule: these are in the library so they can be reused by name, but a video uses ONLY the ones its story needs, never
many at once. They arrive in the codex look (dark screen frames, `illustrative` labels); each one is RESTYLED to our print look
the first time a video uses it (preview shown to the owner first). Real documents carry their real source line, not "fictional sample".
Code: `engine/story_assets/*`, `engine/explainers.py`, `engine/paper_trail.py`, `engine/sets_src/{boardroom,courtroom,documentary_locations,sales_floor}.py`.
Reference notes: `graphics/codex-library/*.md`. Status for all rows: **IMPORTED** (not yet restyled / not yet used).

## Sets (key = `get_set(name)`)
| Name | Key | Good for |
|---|---|---|
| TV Interview Studio (night) | `night/tv_interview_studio` | interviews (e.g. Jensen's "completely normal" clip) |
| Press Conference Stage (day) | `day/press_conference` | statements, announcements |
| Boardroom (day) | `day/boardroom` | board meetings, directors |
| Charity Gala / Luxury Apartment / Mansion Exterior | `night/charity_gala` `night/luxury_apartment` `day/mansion_exterior` | wealth and public image |
| Private Banker's Office / Bank Vault | `night/private_banker` `night/bank_vault` | private banking, vaults |
| Ordinary Office Floor / Startup Workspace / Stock Exchange Exterior / Warehouse | `day/ordinary_office` `day/startup_workspace` `day/stock_exchange` `day/warehouse` | business scenes |
| Courtroom / Courthouse Exterior / Deposition Room / Regulator Hearing Room | `day/courtroom` `day/courthouse_exterior` `day/deposition_room` `day/regulator_hearing_room` | legal and regulator scenes |
| Jail Visiting Room (+call version) / Jail Intake Desk / Cell Corridor | `day/visiting_room` `day/visiting_room_call` `day/jail_intake_desk` `night/cell_corridor` | consequences |
| Investigation Room (night) | `night/investigation_room` | investigators, evidence wall |
| Sales Floor (night) | `night/sales_floor` | call-centre / sales scenes |
| Suburban Home / Hotel Ballroom (seminar) | `day/suburban_home` `day/hotel_ballroom` | victims at home, seminars |
| Public Park / Cafe Booth / Apartment Hallway / Shop Counter / Train Station | `day/public_park` `day/cafe_booth` `night/apartment_hallway` `day/shop_counter` `day/train_station` | everyday life |

## Props and graphics (draw functions on a 960x540 design canvas)
| Name | Code | Good for |
|---|---|---|
| Audit Memo, Corporate Filing, Signed Contract, Prospectus, Pitch Deck | `story_assets.paper_trail_props` | company records, filings (e.g. Megaspeed filings) |
| Court Exhibit Sticker, Evidence Bag, Archive Box | `story_assets.paper_trail_props` | investigations |
| General Ledger, Transfer Record, Vendor Invoice, Case Folder | `engine.paper_trail` | money trail |
| Email Window, Message Thread, Call Log | `story_assets.digital` | briefings, messages |
| Investment Dashboard, Transaction History, Fake Profit Screen, Withdrawal Error | `story_assets.digital` | scam-style screens |
| Check, Wire Receipt, Deposit Slip, Credit Card, Payment Terminal, Bank Statement, Cash Drawer | `story_assets.money` | money movement |
| Desk, Cubicle Walls, Conference Chair, Filing Cabinet, Podium, Queue Posts, Street Sign, Park Bench, Period Phone, Period Lamp | `story_assets.furniture` | set dressing |
| Document Callout, Evidence Inset, Border Highlight, Masked Place Label | `engine.explainers` | highlight a line in a real document or a place on a map |
| Route Map, Port Pulses, Goods-to-Routes (hub with routes) | `engine.explainers` | chip routes Singapore/Malaysia (Part 4), zoom-in locator maps |
| Portrait Reveal / Emphasis Portrait Card | `engine.explainers` | introducing a person on screen |

## Supporting characters (`story_assets.people.draw_person(canvas, slug, x, y, scale)`)
| Name | Slug | Good for |
|---|---|---|
| The Attorney | `attorney` | e.g. Nvidia's lawyer (Part 3/4) |
| The Compliance Officer | `compliance-officer` | export-control and compliance scenes |
| The Auditor | `auditor` | financial review |
| The Judge / The Court Clerk | `judge` `court-clerk` | court scenes |
| The Call-Center Operator | `call-center-operator` | scam-call scenes |
| The Small-Business Owner | `small-business-owner` | shop scenes |

## Nvidia Files Part 1, chapters 2-5 (owner approved 22 Nov 2026)
| Name | Code key | Notes | Status |
|---|---|---|---|
| The Officer | cast `officer` | police uniform, peaked cap (new kit hat_style 'peaked'), badge | LOCKED |
| The Clerk | cast `clerk` | | LOCKED |
| The Manager | cast `manager` | | LOCKED |
| The Lawyer | cast `lawyer` | | LOCKED |
| The Director / The Second Director | cast `director`, `director2` | | LOCKED |
| The Trader | cast `trader` | blue trading jacket + lanyard | LOCKED |
| The Supervisor | cast `supervisor` | | LOCKED |
| The Customer / The Seller | cast `customer`, `seller` | seller wears an apron (new kit spec 'apron') | LOCKED |
| Subscribe-for-next-part card | anim `subscribe_next` | replaces the end screen when the owner skips it | LOCKED |
| Reaching hand (sleeve + fingers) | props `velvet_display(hand_k)` | redrawn from the stick arm | LOCKED |
| Codex sets, first use | `night/investigation_room`, `day/shop_counter`, `day/press_conference`, `night/apartment_hallway`, `day/boardroom` | approved as they are (no restyle) for this video | LOCKED |
| Kit add-ons | kit `hat_style='peaked'`, `badge`, `apron` | usable on any character | LOCKED |

## Nvidia Files Part 1 QA fixes (LOCKED by the owner 24 Nov 2026)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Nvidia logo (rough 2D) | props `nvidia_logo` | green square + white eye swirl + NVIDIA name, drawn fresh (rule 3b) | LOCKED |
| Phone lying flat | props `phone_flat` | on tables, lights up / buzzes | LOCKED |
| Hair dryer in hand | props `hair_dryer` | with sleeve + hand, hot-air lines | LOCKED |
| Handcuffs | props `handcuffs` | two cuffs + 3-link chain, snap shut | LOCKED |
| Delivery scooter with rider | props `scooter_rider` | helmet, jacket, pizza box | LOCKED |
| Paper / phone held in hand | props `paper_in_hand`, `phone_in_hand` | placed at kit.hand_pos | LOCKED |
| Phone pose always holds a phone | kit `_draw_arm` | engine-wide fix | LOCKED |
| Emotion-matched talking mouth | actor `draw` | wide grin only on happy lines | LOCKED |
| Office workstation | ng_scenes `workstation` | desk on legs, drawer, monitor on stand, chair, keyboard, mug | REMOVED (ng_scenes.py deleted 22 Nov 2026) |
| Megaspeed office (repaired desks) | set `night/megaspeed` | LOCKED set changed at owner's request (desks were on the floor) | LOCKED (real-colour night look, 22 Nov) |
| Nvidia office | set `night/nvidia_office` | wall screen, glass meeting room, plants, workstations | LOCKED (real-colour night look, 22 Nov) |
| Newsroom | set `night/newsroom` | TV wall, world clocks, desks | LOCKED (real-colour night look, 22 Nov) |
| Clean top-down desk | set `night/desk_clean` | dark wood, mug ring, pen, laptop corner, empty centre for documents | LOCKED (real-colour night look, 22 Nov) |
| Sounds | audio `page_flips`, `phone_ring`, `pickup`, `footsteps`, `room_tone` | flips, buzz+ring, pickup, steps, hum/murmur/rumble/static | LOCKED |
| Flags | anim `flag` china / singapore / malaysia | simplified national flags | LOCKED |

### Added in The Nvidia Files Part 2 (LOCKED by the owner 24 Nov 2026)
| Name | Code key | Source video | Status |
|---|---|---|---|
| Reporter hand microphone | `props_dc.hand_mic(c, x, y, s, rot, arm)` | nvidia-files-part2 | LOCKED |
| Passport (opens, tag text) | `props_dc.passport(c, x, y, s, rot, open_k, tag)` | nvidia-files-part2 | LOCKED |
| Analyst's study (night) | set `night/study` (`real_places_study.py`) | nvidia-files-part2 ch5 | LOCKED |
| Fund screen (waffle 10x10) | `props_dc.fund_screen(c, x, y, s, t, title, share, grid)` | nvidia-files-part2 ch5 | LOCKED |
| Chip box (H200) | `props_dc.chip_box(c, x, y, s, rot, label_text)` | nvidia-files-part2 ch5 | LOCKED |
| Question card | `props_dc.question_card(c, x, y, s, rot, n, line1, line2, u)` | nvidia-files-part2 ch5 | LOCKED |

### The Nvidia Files Part 3 props

| Name | Code key | Use and reference | Status |
|---|---|---|---|
| Executive chair close-up | `props_nvidia_p3.executive_chair` | High-backed swivel chair for the opening and callback. General furniture reference. [Herman Miller product sheet](https://www.hermanmiller.com/content/dam/hermanmiller/documents/product_literature/product_sheets/eames_soft_pad_executive_chair_product_sheet.pdf) | PENDING |
| Purchase order and shipping record | `props_nvidia_p3.trade_documents` | Illustrative forms with separate buyer and destination highlights. [Purchase order layout](https://www.bepragma.ai/blogs/ultimate-guide-to-purchase-order-format-templates-best-practices) · [FedEx shipment fields](https://www.fedex.com/content/dam/fedex/meisa-middle-east/downloads/IN_EN__2021_05_master_web_Oxygen-Concentrators-Import-SOP_mkt.pdf) | PENDING |
| Senate witness microphone | `props_nvidia_p3.witness_microphone` | Tabletop gooseneck microphone for the closing shot. [Senate Banking Committee hearing photo](https://www.banking.senate.gov/newsroom/photo-gallery/considering-the-index-fund-voting-process) | PENDING |

## LiveWire painted assets

Owner-approved on 29 November 2026. The source video is [LiveWire](videos/livewire/). The renderer loads these IDs from the [asset manifest](videos/livewire/assets/asset-manifest.json).

| Name | Code key | Status |
|---|---|---|
| [Harley-style showroom](videos/livewire/assets/backgrounds/showroom.png) | `B1` · `livewire/backgrounds/showroom` | LOCKED |
| [Dealership sales counter](videos/livewire/assets/backgrounds/sales-counter.png) | `B2` · `livewire/backgrounds/sales-counter` | LOCKED |
| [Test-ride forecourt](videos/livewire/assets/backgrounds/forecourt.png) | `B3` · `livewire/backgrounds/forecourt` | LOCKED |
| [Electric motorcycle R&D lab](videos/livewire/assets/backgrounds/lab.png) | `B4` · `livewire/backgrounds/lab` | LOCKED |
| [Assembly area](videos/livewire/assets/backgrounds/assembly.png) | `B5` · `livewire/backgrounds/assembly` | LOCKED |
| [Independent workshop](videos/livewire/assets/backgrounds/workshop.png) | `B6` · `livewire/backgrounds/workshop` | LOCKED |
| [2019 Harley-Davidson LiveWire](videos/livewire/assets/motorcycles/2019-livewire.png) | `M1` · `livewire/motorcycles/2019-livewire` | LOCKED |
| [2021 LiveWire ONE](videos/livewire/assets/motorcycles/livewire-one.png) | `M2` · `livewire/motorcycles/livewire-one` | LOCKED |
| [S4 Honcho Trail](videos/livewire/assets/motorcycles/s4-honcho.png) | `M3` · `livewire/motorcycles/s4-honcho` | LOCKED |
| [2014 Project LiveWire prototype](videos/livewire/assets/motorcycles/2014-prototype.png) | `M4` · `livewire/motorcycles/2014-prototype` | LOCKED |
| [Covered middleweight concept](videos/livewire/assets/motorcycles/concept-middleweight.png) | `M5` · `livewire/motorcycles/concept-middleweight` | LOCKED |
| [Covered lightweight concept](videos/livewire/assets/motorcycles/concept-lightweight.png) | `M6` · `livewire/motorcycles/concept-lightweight` | LOCKED |
| [The Customer / test rider](videos/livewire/assets/characters/customer.png) | `C1` · `livewire/characters/customer` | LOCKED |
| [The Dealer](videos/livewire/assets/characters/dealer.png) | `C2` · `livewire/characters/dealer` | LOCKED |
| [The Mechanic](videos/livewire/assets/characters/mechanic.png) | `C3` · `livewire/characters/mechanic` | LOCKED |
| [Blank price tag](videos/livewire/assets/props/price-tag.png) | `P01` · `livewire/props/price-tag` | LOCKED |
| [Model placard](videos/livewire/assets/props/model-placard.png) | `P02` · `livewire/props/model-placard` | LOCKED |
| [Motorcycle key](videos/livewire/assets/props/motorcycle-key.png) | `P03` · `livewire/props/motorcycle-key` | LOCKED |
| [Key hook rail](videos/livewire/assets/props/key-hook-rail.png) | `P04` · `livewire/props/key-hook-rail` | LOCKED |
| [Folded brochure](videos/livewire/assets/props/brochure.png) | `P05` · `livewire/props/brochure` | LOCKED |
| [Full-face helmet](videos/livewire/assets/props/helmet.png) | `P06` · `livewire/props/helmet` | LOCKED |
| [Motorcycle stand](videos/livewire/assets/props/motorcycle-stand.png) | `P07` · `livewire/props/motorcycle-stand` | LOCKED |
| [Charging cable](videos/livewire/assets/props/charging-cable.png) | `P08` · `livewire/props/charging-cable` | LOCKED |
| [Dual-gauge dashboard](videos/livewire/assets/props/dashboard-housing.png) | `P09` · `livewire/props/dashboard-housing` | LOCKED |
| [Battery housing](videos/livewire/assets/props/battery-housing.png) | `P10` · `livewire/props/battery-housing` | LOCKED |
| [Power controller](videos/livewire/assets/props/power-controller.png) | `P11` · `livewire/props/power-controller` | LOCKED |
| [Orange fairing panel](videos/livewire/assets/props/fairing-panel.png) | `P12` · `livewire/props/fairing-panel` | LOCKED |
| [Torque wrench](videos/livewire/assets/props/torque-wrench.png) | `P13` · `livewire/props/torque-wrench` | LOCKED |
| [Rent envelope](videos/livewire/assets/props/rent-envelope.png) | `P14` · `livewire/props/rent-envelope` | LOCKED |
| [Invoice blank](videos/livewire/assets/props/invoice.png) | `P15` · `livewire/props/invoice` | LOCKED |
| [Workshop ledger](videos/livewire/assets/props/ledger.png) | `P16` · `livewire/props/ledger` | LOCKED |
| [Calendar divider](videos/livewire/assets/props/calendar-divider.png) | `P17` · `livewire/props/calendar-divider` | LOCKED |
| [Operating-statement blank](videos/livewire/assets/props/statement-sheet.png) | `P18` · `livewire/props/statement-sheet` | LOCKED |
