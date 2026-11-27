---
name: documentary-script
description: "Writes researched, fact-checked scripts for long-form 16:9 animated documentaries (money stories, corruption, scams, rackets, fraud, business scandals) for a US audience, in one fixed retention-first story structure (Template A). Use when the owner asks for a documentary script, a story video script, or names this skill. Produces 3 outline options, then the full script with speaker labels, text cards, counters, chapter titles, a sources list and a machine-readable script file for the animation step."
---

# Documentary script (Template A)

Use Template A for money stories, corruption, scams, rackets, fraud, and business scandals. Ask the owner for
runtime and language. Tell the story through a calm narrator and short character scenes. Use American English
for the US channel and follow the Hindi workflow in `CLAUDE.md` for the Hindi channel.

Apply the storytelling techniques from the owner's research and four reference transcripts in original scenes.
**Never copy any creator's script, wording, story order, characters or titles.**

---------------------------------------------------------------------------------------------------------------------
## 1. Hard rules (always)

**Truth and fairness**
- Every factual claim is researched (web search is required; if it is unavailable, say so and stop).
- Prefer primary sources: court records, indictments, plea agreements, judgments, DOJ / SEC / FTC / CFTC / FBI /
  state AG press releases, regulator filings (10-K, 8-K), congressional records, company statements. Then major
  outlets (AP, Reuters, NYT, WSJ, Bloomberg, FT, WaPo). Note the date of every number.
- **Proven vs alleged:** a conviction, plea or judgment is stated as fact; charges, lawsuits and reports are
  "charged with", "accused of", "according to". Never call a person guilty without a conviction or plea.
- Real people only as documented. **No invented quotes.** Dialogue moments are dramatised: they may paraphrase what a
  person is documented to have said or done, never put new claims in their mouth. Mark dramatised lines in the
  script file (`"dramatised": true`).
- Private individuals (victims, family members) are not named unless they chose to be public.
- Keep a **"not checked / uncertain"** list and show it to the owner.

**Safety**
- Money content is education, not advice: no buy/sell tips, no promises of returns. Add "not financial advice"
  to the description when money decisions come up.
- Scam and racket stories explain *how people were fooled and how to spot it*, never step-by-step instructions to
  run a scam.

**Craft**
- Write as if telling one person the story out loud. Keep most sentences short (median 6–8 words, many 3–5).
  Mix in medium sentences and occasional longer ones when the thought needs room. Keep headings out of the voiceover.
- No "in this video", no "subscribe", no "like", no wrap-up phrases ("to sum up", "in conclusion").
- Original wording every time.

---------------------------------------------------------------------------------------------------------------------
## 2. Workflow

0. **Read the repo first** (`CLAUDE.md` step 1): the script must match how the engine and past videos work.
1. **Brief.** Ask together whether the owner has a script, has a topic to research, or wants ideas. Also ask
   for the target runtime, audio language, and Windows PC or cloud for the eventual render. Follow the search-demand
   rule in `CLAUDE.md` and show the evidence before the owner settles on the topic and working title.
   If the owner has a script, fact-check it and fit it to Template A; wait for the owner to lock the final script.
   After it is locked, list the new characters, places and props it needs (see `CLAUDE.md` step 3).
2. **Promise and research.** Write one sentence that says what the title leads the viewer to expect and what the
   story will let them understand. Note one thumbnail image or object that could express that promise. Use it
   to plan the hook and leave finished thumbnail work to the final stage. Build the fact sheet in section 3.
3. **Three outline options.** Use the same facts through three distinct angles, such as following the victim,
   investigator, or money. For each, show the working title, first three spoken lines and opening image, four
   chapter titles, first fresh finding after the hook, midpoint twist, financial thread, motif, and proposed
   final line or image. Check the outline against section 5. Recommend one with a reason and wait for the owner
   to pick or mix.
4. **Full script.** Before drafting the middle, write the first and last lines or images for the chosen angle.
   Work backward from the ending to plant the details that earn it, then write the script in Template A.
5. **Self-check.** Read it aloud and fix the issues in section 9 before showing the draft.
6. **Deliver** the outputs in section 10. Get the owner's approval before saving, committing, pushing, or rendering.

---------------------------------------------------------------------------------------------------------------------
## 3. Research method
- Build a fact sheet with the dated timeline, the money trail (who paid whom and how much), the people and
  their roles, what is established or alleged, sourced numbers, and documented quotes.
- Two independent sources for every central fact; one primary source wherever one exists.
- Convert each big number into a comparison familiar to the intended audience (section 7). Use official
  population figures for per-person comparisons and show the math in the fact sheet.
- Find the **wallet link**: how the story reaches the viewer's money (taxes, prices, pension / 401(k), bank fees,
  insurance, a fund they own, a product they buy). It must be true and sourced, never forced.
- Find the **midpoint twist** in the facts: the reveal that flips the story (an investigator was already watching,
  the victim was in on it, the money went somewhere unexpected).
- Gather material that can be shown or heard in a scene, such as a dated public statement, a document somebody
  received, a recorded exchange, or an observed reaction. For each major reveal, identify the evidence behind
  the expectation and the evidence that changes it. If the body only repeats familiar headlines, return to
  the sources for a useful discovery, clearer explanation, or more revealing example.

---------------------------------------------------------------------------------------------------------------------
## 4. Template A (the structure - do not change the order)

Use one continuous story. Weave the sourced financial stakes into the action, in line with the owner's
no-wallet-chapter rule in `CLAUDE.md`. Use 155 spoken words per minute as an English planning estimate and
reserve time for cards, pauses, and the ending. Scale the time ranges to the approved runtime and adjust
delivery estimates for the chosen language.

| Time (10 min) | Share | Words | Beat | Must contain |
|---|---|---|---|---|
| 0:00-0:45 | 7.5% | ~115 | **HOOK** | Start inside a decisive action. In the first 5 s, the first spoken line and opening picture confirm the title's promise. Set up an expectation and complicate it with a sourced detail. Use dramatic irony when the record shows what someone in the scene knew. Give a stakes number by 0:20, an early clue to the financial stakes, and a question that points toward the next scene. Then the title card. |
| 0:45-2:30 | 17.5% | ~270 | **CH 1 - ORIGIN** | Give the viewer a fresh, sourced beat immediately after the hook. Introduce the main person or organisation through what they do and use one telling detail where it helps explain their stakes. Plant a detail that pays off later, and leave a question the next chapter will pursue. |
| 2:30-4:15 | 17.5% | ~270 | **CH 2 - THE OPENING** | The problem or the opportunity (the "locked door"). Pay off one hook loop, open a new one. One analogy scene. Cliffhanger. |
| 4:15-5:15 | 10% | ~155 | **CH 3 - THE PLAN** | How the scheme / plan worked, step by step in plain words, with one A-vs-B or everyday analogy. Cliffhanger. |
| 5:15-6:00 | 7.5% | ~115 | **MIDPOINT TWIST** | Deliver the strongest sourced reversal in its own line. Give it a short hold or music drop and let the picture or text card carry the beat before explaining what changed. |
| 6:00-9:00 | 30% | ~465 | **CH 4 - THE FALLOUT** | Follow the consequences and show where the money goes or who bears the risk. Name the sources aloud where attribution matters. Make the financial explanation part of a scene where it matters. Leave the final question or image for the callback. |
| 9:00-9:40 | 6.7% | ~105 | **CALLBACK ENDING** | Return to the opening phrase, image, or object with a changed meaning. Pay off the title promise and finish on a memorable line or earned question and image. Follow the owner's end-screen decision. |

Total ~1,500 words for 10 minutes.

**Chapter titles:** 2-5 words, intriguing, never descriptive ("The Second Key", "Paper Profits", "The Quiet Phone",
"Nobody Counted", "The Empty Office"). Shown on a chapter card. Never reuse another creator's titles.

---------------------------------------------------------------------------------------------------------------------
## 5. Retention rules (apply everywhere)
1. **Something new every 20-30 s:** a text card, a dialogue moment, a counter, a stamp, an analogy, a time/place jump.
2. **Loop stacking:** at least 2 open questions are always alive; close one only after opening another.
3. **Re-hook** at the start of every chapter (restate the stakes or the open question in one line).
4. **Cliffhanger** as the last line before every chapter card (a short line that makes the next chapter necessary).
5. **Set-up -> payoff:** at least 3 planted details pay off later ("Later, someone will.").
6. **Running motif:** one repeated phrase, object or countdown word, 3-5 times, last time in the ending.
7. **Turn phrases** (vary them, don't overuse): "But here's the strange part." "What nobody knew..." "And here's where
   this reaches your money." "That's his problem. Here's yours."
8. **Comedy breaks tension:** a short dry joke or absurd true detail about every 90 s.
9. **No ending signals** before the last 30 s.
10. **Check the logic of the outline.** For each major transition, ask what complicates the previous beat
    ("but") or follows as its consequence ("therefore"). Use a causal link only when the sources support it.
    When two events are parallel or simply chronological, make that relationship clear. This is an outline test,
    so vary the actual spoken transitions.
11. **Build toward a stronger reveal.** Give the audience a worthwhile discovery early, then build to a more
    consequential one. Keep the order faithful to the timeline or clearly cue a flashback or flash-forward.
    Establish the documented expectation first, deliver the fact that overturns it, then hold briefly before
    explaining its effect. Use a pause cue in the voice notes and a hold or audio cue in the shot hint.
12. **Move between scene and context.** For each major beat, identify what happened, why it matters, and how
    it connects to the next action. Show a specific scene or piece of evidence, widen briefly to explain its
    stakes, then return to action. For an abstract financial mechanism, illustrate it with a concrete example
    and connect it back to the people affected. End sections with the next question arising from the answer just delivered.

---------------------------------------------------------------------------------------------------------------------
## 6. Scene writing and dialogue
- **Place, action, speech, and thoughts (PAST).** For a decisive scene, establish a recognizable place or
  date with a detail that matters, then use an active verb to bring the viewer into the action. Include a
  short documented exchange where it changes the scene. Use a real person's thoughts only when the person
  described them on the record. A public position, a choice, or a document can supply the expectation when
  the person's thoughts are unknown. Use the parts of PAST that serve the scene.
- **Show emotion through behavior.** Look for an observed gesture, hesitation, expression, or action.
  Where the record gives no such detail, let a sourced choice or a clearly labeled generic reenactment carry
  the emotion. Put visible behavior in `shot_hint` and distinguish an illustrative image from a factual depiction.
- Aim for about a quarter of all lines in dialogue scenes. Each exchange runs up to 10 seconds across two
  speakers and two to four lines. Use it to turn a fact into a scene, often ending on a pointed line or a joke.
- Use short verbatim quotes for real people, or a clearly labeled paraphrase of a documented exchange.
  Use short, conversational dialogue for generic dramatized roles (officer, accountant, banker, investor,
  clerk) to illustrate a sourced fact. Mark dramatized lines with `"dramatised": true`.

## 7. Numbers
- At most one big number per 30 s. Every big number gets: a source + date, a relatable conversion ("about $1,700 for
  every American", "a new car for every...", "$650 of every $10,000 in your fund"), and a **counter** in the script
  file (from, to, unit, colour: gold = money, orange = loss).
- Round for speech ("about $4.8 billion"); keep the exact figure in the fact sheet.

## 8. Text cards
- 15-20 per 10 minutes: the strongest sentence of a section, typed word by word on screen.
- Always: the shock line, the irony line, the midpoint twist, the final question. Max 12 words per card.

---------------------------------------------------------------------------------------------------------------------
## 9. Self-check before showing (all must be true)
- [ ] The first spoken line and opening image confirm the title promise within five seconds. The early stakes
  and the unanswered question give a clear reason to stay.
- [ ] Four chapters, midpoint twist, and callback ending follow the scaled Template A. Financial stakes are
  woven into the story. The final line or image pays off the title promise.
- [ ] The first beat after the hook offers a fresh sourced detail. Each later turn adds a complication, a
  supported consequence, or a clearly signaled parallel development. The biggest reveal has a setup and hold.
- [ ] Decisive scenes use specific actions and purposeful dialogue. Sourced or clearly illustrative behavior
  carries emotion. Real people's thoughts and quotes are documented and attributed.
- [ ] Every chapter starts with a re-hook and ends with a cliffhanger.
- [ ] >= 2 open loops at all times until the ending; >= 3 set-up/payoffs; motif used 3-5 times.
- [ ] Something new every 20-30 s (check the line list).
- [ ] Every number sourced, dated, converted; proven vs alleged correct; no invented quotes; private people unnamed.
- [ ] No "subscribe", no "in this video", no wrap-up phrases; original wording.
- [ ] Read aloud with one sentence per line in the working draft. Listen for runs of similar lengths or
  cadences, stiff phrasing, and rushed reveals. Time the draft with cards and holds included.

---------------------------------------------------------------------------------------------------------------------
## 10. Outputs
1. **`script.md`** (for the owner): title + 3 alternatives, the outline, the full script with beat headers, speaker
   labels, `[CARD]` marks on text-card lines, `[COUNTER from->to]` marks, chapter titles, word count, and length.
   Include the viewer promise, opening image, and ending payoff in the outline. Keep production cues out of spoken copy.
2. **`script.json`** (for the animation step): one entry per line:
   `{"id": "n014", "beat": "CH2", "chapter": "The Second Key", "speaker": "NARRATOR", "text": "...",
     "card": false, "counter": {"from": 0, "to": 4800000000, "unit": "$", "colour": "orange"},
     "dramatised": false, "sources": ["S3"], "shot_hint": "top-down desk, ledger slides in"}`
   Use `shot_hint` for the opening image, visible actions, and reveal holds. For Hindi, follow the existing
   `lang`, `say`, and `text` conventions in `CLAUDE.md`.
3. **`voice_script.md`** with lines grouped by speaker and delivery notes for the owner's voice tool. Mark the
   few pauses that give a consequential line or reveal room to land.
4. **`sources.md`**: numbered sources (S1...) with title, publisher, date, URL, and what each supports; plus the
   "not checked / uncertain" list.
5. **YouTube chapters** (timestamps from the template) and a description draft with sources.

Then tell the owner plainly: the length, the angle chosen, which facts are uncertain, and which lines are dramatised.
