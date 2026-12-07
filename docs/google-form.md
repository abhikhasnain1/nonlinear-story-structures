# Google Form for suggestions

GitHub forms need a GitHub account, which keeps many writers out. This form needs no account. Create it once in your
own Google account, then paste its link into `data/config.json` as `googleFormUrl`. The site's Contribute page then
shows an "Open the form" button.

## Settings

- Title: **Suggest a change to the Field Guide to Nonlinear Story Structures**
- Description: *Tell us about a story shape, a storytelling tradition, a source, a mistake or a translation. Plain
  words are fine, and you may write in any language.*
- Settings → Responses: do **not** collect email addresses; do not require sign-in.
- Responses → link to a Google Sheet, so suggestions can be reviewed in one place.

## Questions

1. **What would you like to suggest?** (multiple choice, required)
   - A new story shape
   - A storytelling tradition or an interactive-fiction community
   - A source (essay, talk, paper, book)
   - A mistake to fix
   - A better translation
   - Something else
2. **Where in the guide?** (short answer) — *Paste a page link if it is about an existing page.*
3. **Tell us about it** (paragraph, required) — *For a shape: how the scenes are arranged, where it splits, joins or
   loops, and who decides what comes next. For a tradition: how its stories are arranged, and anything that is
   sacred, restricted or living practice.*
4. **Examples** (paragraph) — *Works, games, books, performances or traditions that show it, and where they come
   from.*
5. **Sources** (paragraph) — *Links or references. Leave empty if you do not know any.*
6. **Language you wrote in** (short answer)
7. **How should we credit you?** (short answer) — *A name or handle for the credits list. Leave empty to stay
   anonymous.*
8. **May we contact you with a question?** (short answer, optional) — *Only if you want: an email or handle. We will
   not publish it.*

## After a suggestion arrives

Add accepted contributors to `data/credits.json` as `{ "name": "...", "for": "what they contributed" }`.
