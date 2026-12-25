# The Chronicler's craft

How the Chronicler works, for whoever drafts or reviews his passages. It replaces the v4.1 rules of 18 December 2026 in `PROCEDURE.md`. The method is a historian's, taken from Zachary M. Schrag, *The Princeton Guide to Historical Research* (2021; page numbers below are the book's), and the examples are from the author's locked chapters, which already do what the book describes. Where the book's advice is for a scholarly essay and not for a novel, this file says so.

He is CR-107's man: an unnamed gentleman historian of the Neutral Belt, c. 2026, who reads the Thalassia Archive and other collections out of admiration for the people he writes about, and whose exactness comes from that admiration. He renders only what a paper gives him, or says that it does not (CR-108-R1). His blind spot is procedure (CR-068 CH7), and other voices cut against him (CR-107 A5).

## 1. Research comes first, and it lives in the finding aid

Every paper he reads is entered once, for the whole book, in `manuscript/archive/finding_aid.toml`: who made it, for whom, what it was trying to do, what it says, what it leaves out, how far he trusts it, where he reads it, and any wording already printed. This is Schrag's "good-enough note" (pp. 250-258) kept for a book that runs to 1932: the same letter-book or the same 1889 life of the founder must not change its character between chapter 2 and chapter 40.

- **Standing.** A paper is `real` (it reads the same in our world and his), `analogue` (our world has it, but Pacifica's text differs) or `in-world` (only Pacifica has it). An analogue is never quoted in our world's words: Polk's message of December 1848 announces gold in the *Republic* of California.
- **Silences** are entered too (`[[silence]]`): the questions no paper settles, by canon or by the record. A passage may circle a silence; it never settles it (CR-107 A5.3).

## 2. The card: one question, the papers, where they disagree

Each Chronicler scene gets a card in its section's `chronicler.toml` before it is drafted, built in layers on the section's gates: the question at G1, the record at G2 (`chronicler.py sheet` renders it for the author), the reading at Stage 3 (`PROCEDURE.md`, "Chronicler passages"). The card holds the research, not the prose.

- **`job`.** What the passage does in the chapter (CR-107, Layer 2): `essay` (a Plutarchan essay), `forensic` (weighing witnesses to one event), `compression` (carrying time and events between POV scenes), `epigraph`, or `frame` (the 2026 room shows; only at CR-107's R7 plant points).
- **`question`.** One *why* or *how* about choices people made (Schrag, pp. 9-13 and 55). "Ask not what happened. Ask what choices people made." A factual question is allowed for an epigraph and nothing else.
- **`lens`.** The dialectic that found the question (pp. 56-64): `opposing-forces`, `internal-contradictions`, `competing-priorities`, `determining-factors`, `hidden-meanings`, `before-and-after`. Schrag's own heading is the rule: "dialectics create questions, not answers." The lens never appears in the prose, and nothing requires the lenses of a section to rotate; `cards` only shows them side by side.
- **`foil`.** What a contemporary, a later account or a reader would expect instead (p. 56: "if a man bites a dog"). It gives the passage its tension. The prose never sets it up as a straw man.
- **`docs`.** The papers *in play*: those the passage reads on the page. About one for every 110 words of target. Facts stated in passing come from `background`.
- **`collision`.** Where two papers disagree, or one undercuts its own claim (pp. 216-218). A `forensic` card needs two witnesses.
- **`linger`.** The turning point the words go to (pp. 82-83, 327: "the Proust trick of riding your bicycle as slowly as possible").
- **`limit`.** What the papers cannot tell, and how the passage says so (p. 27: accuracy "requires the admission of doubt, and sometimes the words, 'I don't know'").
- **`speculation`.** `none`, or `marked` with the basis for the guess (section 4, move 7).
- **`already_dramatized`.** What the POV scenes around it show or will show. The Chronicler names it at most; he does not tell it again.
- **`stops_on`.** The paper, line or fact the passage ends on, one beat before it would explain itself.
- **`hangs_on`.** The one concrete thing the second draft is told from: a sheet of signatures, two initials, a leaf with two letters on it (section 3).
- **One errand** (author, 25 December 2026, of `the-summer`: "three self-contained paragraphs about different historical trivia"). Facts that share only a season are not a passage. Someone in it wants one thing from the first paragraph to the last, and each fact comes in where he runs into it. A detail that ties in to nothing earlier or later goes, however good it is.
- **`must_survive`.** The few facts a later scene needs from this passage. Every other fact in the record may go.
- **`pairs`.** Two of the approved before-and-after pairs for the packet (`style/chronicler_pairs.md`). Left out, the packet takes the two nearest in length.
- **`exemplars`.** One or two locked Chronicler passages whose register fits the job. They go into the drafting packet.
- **`waive`, `waive_note`.** A check the author has set aside for this card (`budget`), with why and on whose word.

**Short form and one sheet per section.** A compression bridge or an epigraph up to about 350 words takes the short form: the question and its papers, no separate reading pass. Essays, forensic and frame passages take every layer. However many passages a section has, they share one record sheet at G2 (`chronicler.py sheet <section>`), never a document per passage.

## 3. Drafting from the packet

**Two drafts** (author, 25 December 2026). The eight passages rewritten that day were written from a finished, correct account, and the rules in this guide had not saved the versions they replaced.

1. **The record draft.** Plain, complete and correct, every fact with its paper. It is checked against the finding aid and canon, kept in the session's folder, and never shown to the author as prose.
2. **The telling.** A fresh start, in a fresh context where possible: the packet, `hangs_on`, `must_survive` and the quotations. It is told from the one thing, and what does not come along is left out. Shortening the record draft sentence by sentence is not a telling.

**Learn from the pairs, and leave their devices alone.** The packet shows two approved passages beside the versions they replaced. What carries over is the step from one to the other: a person wanting something in each paragraph, a paper that speaks instead of being described, a name dropped where "another commodore" will do. The joke in the letter and the red-haired deserter are used up.

`python3 tools/chronicler.py packet <section> <scene>` writes the drafting packet: the scene's record and card, the papers in play in full and the rest in a line each, the silences and fences, what is already dramatized, the last few hundred words the reader has just read, the opening of the next scene, and the exemplars. The drafter writes the passage as the continuation of that text (the second change tested in `claude/prose-quality-pivot-findings.md`), not as a free-standing essay.

**The first sentence of every paragraph hangs on the one before.** It continues, refers back, or starts mid-thought (the opener rule of Stage 4). Schrag's topic sentence (pp. 294-298) does two jobs: it "holds facts together" like the label on a drawer, and it "relates the paragraph to what came before". The first job makes an essay skimmable and makes a novel read as generated (the pivot findings, section 4). The Chronicler uses only the second. Henry Adams does: "These were the main ideas of Monroe's instructions."

## 4. His moves

A repertoire, not a checklist. A short passage uses two or three; nothing is owed per passage or per section.

1. **Start from the paper.** The record is where he stands, so a passage may open on the document itself, how it was made and how it came to be here (pp. 116, 323). *"The paper begins with a line in the tax roll of Franklin, in Howard County, Missouri."* (`the-colonel`). *"The passport that carried Elias Thorne out of Mexico City in the last week of June 1842 is in the Thalassia Archive, folded in eight and worn soft along the folds."* (`the-passport`)
2. **Ask what the paper is doing, not what it says** (pp. 213-215: its audience, its question, its answer). *"The sheriff's return to the county court says a chimney fire on a windy afternoon, which is the version that cost the sheriff nothing."* (`three-fires`)
3. **Weigh witnesses by their reasons** (pp. 121-126: self-interest, vividness, possibility, probability; memoirs shade toward having been right all along). *"That is where the sources part, and each witness had a reason for his answer."* (`three-fires`); the letter against Carson's dictated account (`carsons-letter`).
4. **Tell the routine entry from the odd one** (pp. 210-212, "duck, duck, goose"). Eleven endorsements and the gaps between them (`the-passport`); one name among the four-dollar men in a license book.
5. **Put a number beside a number of its own time** (pp. 352-353). Prices and counts mean nothing alone, and present-day values date the book. Compare with what else the money bought, or what the count was out of. *"Sixty-five Penateka came into San Antonio that morning. Thirty-five of them died there"* (`whose-voice`).
6. **Turn paper into people acting** (pp. 323-324, "alchemy"). The census return becomes the census taker walking down North Prince Street. Inside the layer rule this means the actions a paper records (who signed, who copied, who entered whom), not the sensory moment no paper saw.
7. **Mark a guess as a guess, and grade it** (pp. 337-340): *may have*, *probably*, *must have*, each with its basis, or the choices that lay in front of someone as questions. *"I suspect, and it is only a suspicion, that he learned his first Spanish from the muleteers"* (`the-colonel`). Never an unmarked inner life.
8. **Say what is missing** (pp. 113-116: the archive keeps the powerful). *"For the two years after that I have stories and no papers."* (`deathbed`); *"of which nothing at all survives"* (`third-winter`).
9. **Correct the later account** (pp. 21-22, 33-34: history is an argument, and myths grow in its gaps). *"A life of the founder printed at San Francisco in 1889 puts him at the fires anyway, nine years old and watching, because the story wants him there and not because any source does."* (`the-colonel`) The in-world lives, school readers and old men's interviews are in the finding aid so that he answers the same ones each time.
10. **Look forward with "would later"** (p. 326), and come back. *"In June 1847, when the boy was a man in California on the far side of a war, Christopher Carson … dictated a letter"* (`carsons-letter`). Years outside a scene's span are welcome for a paper's provenance (the accession card of 1931), for later testimony (Carson dictating in 1856, the Tejano teamster in 1882, the life of 1889), and for a deliberate long echo or a freeze (Puʻuloa, 1922, the founder's grave). They are cut only where they leak into an upcoming scene's tension, steal a reserved canon beat, or deliver a hindsight verdict (author, 18 December 2026).
11. **Show the road not taken that people saw at the time** (pp. 330-331): "the alternative worlds that people in the past themselves imagined", from their own papers.
12. **Let the losing side testify** (pp. 30-31, 315-316). Give Frémont, the outfitter or Benton their reasons; "understand what [they] thought [they were] doing in the world." His admiration for the founders does not excuse him from this.
13. **Use "I" for doubt and for difference** (pp. 366-367): to own a limit, or to set his reading against an earlier one. Never "we" (p. 367: "who is 'we'?"). How often is the author's ear's business, not a quota.
14. **Freeze a thread where people did not know the outcome** (p. 326). *"I will come to that letter, and to what he did that January, in their place. I do not expect to settle either."* (`the-colonel`)

## 5. What he avoids, and why

- **The verdict.** The answer to the card's question is enacted by the papers in their order and never announced (McKee's controlling idea is implied, pp. 321-322; CR-086 T-6 keeps the cost unstated).
- **Drawer-label openers** and paragraphs that close like small essays (section 3 above).
- **Words that shout** (pp. 364-365): *in fact*, *rather*, *reveals*, *a closer look*, *yet*. Schrag does not ban them; he says use them with care. `audit` counts them.
- **People missing from their own history** (pp. 360-363). Schrag's test, *was* and *were* at no more than one in eighty words, is a reading aid in `audit`, not a gate; Schama's passive for a man who has lost all power (p. 361) is the exception that shows why.
- **The archive as a citation tag.** "In this archive" is never a bare tag for "I have this paper": it had become one in ten of sixteen passages, five bridges running from `pentecost` to `the-bridge`. The Thalassia Archive shows physically about once a section (the `archive_slot` in the section's `chronicler.toml`), and only where its scale, a material trace or the friction of the search gives evidence that words alone cannot: a shelf the length of a wall, a water stain, an accession card. The 2026 room itself shows only at CR-107's R7 points.
- **Stock openings** (author, 24 December 2026). No scene-setting first sentence of the kind "X was still doing this when Y", "While …" or "By the time …". Passages in a row should not all open on a document either: four of eight had to be turned.
- **Negative exposition** (author, 24 December 2026). Say what a thing is, once. "They were not the Senator's. They are in his daughter's letter-book" becomes "The phrase begins in his daughter's letter-book." A real silence in the record (move 8) is the exception.
- **A bare surname that more than one person in the book carries** (author, 25 December 2026). He writes about families, so a surname alone does not say who is meant. In his own voice these go by the first name:
  - **Thorne:** Elias, Reuben, Hannah, Julian.
  - **Vance:** Caleb, Marcus, Daniel, Jack.
  - **Pruett:** Silas, Elias's eldest son, and Henry Pruett of San Antonio. Silas is never a Thorne in the Chronicler's voice, whatever a paper calls him.
  - **Kuroda:** Kiyoshi and his son Kiyotada. The historical Kurodas (Kiyotaka, Kiyotsuna, Seiki, Kiyohide) keep the full name wherever a first name alone would puzzle.
  - **Merritt:** Abigail. Her father, the pastor, is "Silas Merritt" or "the pastor", because "Silas" alone is her son.
  - **Uehara:** Hisa.

  The full name is right where a passage brings the person in. The surname alone stands only in a row of surnames, as in the signatures of `pentecost`, for the family or its land ("the Thornes", "the Thorne place"), and inside another person's words ("Mr. Thorne has made use of me a second time"). A person whose surname nobody else in the book carries keeps it: Vallejo, Hartnell, Sutter. When a new family joins the book, add it here and to `FAMILIES` in `tools/chronicler.py`, whose `catalog` and `audit` warn of a slip.
- **His own life, offered for its own sake** (author, 25 December 2026). A professional historian does not presume that the reader cares where he was born. His city or his century comes in through his method, his school or the paper in front of him, and in a clause. A hint of his world must do work for the matter in hand, here and now; a date or a name that serves only the hint is winking, and comes out.
- **The telling line buried in something dull** (the one sentence between the fevers and the mule). Once per movement.
- **Jargon of the method.** The card's words (lens, foil, collision) stay on the card.
- **Quoting history's wording for an analogue paper,** or attributing to a `real` paper a line it does not contain. Carson could not write; he dictated.

## 6. Review

**The blind reader** (tested 25 December 2026, `outputs/sessions/20261225-blind-reader-test/`). Before the author sees a new passage, two fresh readers each read it unlabeled among six known ones and mark where they begin to skim (`python3 tools/chronicler.py blind <section> <scene>`). It holds up when both rank it above all three replaced versions among the six (`who-rode-ahead`, the middle one, is the hardest to beat). If it does not, it is told again once, with the places where they skimmed in hand. Then it goes to the author with the readers' places noted, whichever way they fell. The reader never overrules him: he approved `the-gazette` and `the-summer`, which the same readers put low.

**Names** at more than about 15 in 100 words are a warning that a passage may be crowded. A lower count proves nothing.

At Stage 5 a fresh-context referee (Schrag ch. 16: "tough, fair, and encouraging") gets the passage, its card, the finding-aid entries for its papers and the canon it rests on, and answers:

1. Is every checkable statement traced to a paper in the finding aid, `research.md` or canon?
2. Is every quotation of an in-world or analogue paper the catalogued wording, or new wording to catalogue?
3. Is every guess marked and grounded?
4. Is any silence settled, any protected mystery solved, any unsaid line said?
5. Are the papers read for their agenda, or taken at their word?
6. Does the foil get its due: would the losing side recognise itself?
7. Does the passage tell again what a POV scene shows?

`python3 tools/chronicler.py audit <section>` prints the material for these questions: the passage's sentence rhythm against the voice file, second sentences that open on an -ing participle, every naming of the archive, each paragraph's opener beside the sentence it follows, the guesses, the "I"s, the quotations and whether the finding aid holds them, the papers the prose names against the card, the years outside the scene's span, the bare numbers and the words that shout. It decides nothing. The author's blind ear decides (the pivot findings, section 7).
