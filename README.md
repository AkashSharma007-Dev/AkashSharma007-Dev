# Akash Sharma

**Turning other people's messy Excel sheets into software they stop complaining about.**

I build small, sharp business tools — the unglamorous kind that quietly replace a
spreadsheet someone has been fighting with for years. Desktop apps, internal web apps,
and workflow automation.

Solo, end to end: I scope it, build it, ship it, and I'm the one who picks up the phone
when it breaks.

---

## Shipped

### Invoice Generator — Lamaira Travel & Tours

A Windows desktop app in **daily production use** at a travel agency in Lusaka, Zambia.

Their accountant used to hand-edit an Excel file for every invoice — retyping the
letterhead, re-checking the totals, and fixing the same four layout faults each time.
Now it's a form on the left, the finished document live on the right, and a PDF one
click later.

- **Two documents from one app** — an A4 landscape invoice and a Tally-style
  Ledger Account statement, each rebuilt 1:1 from the spreadsheet it replaced.
  Same colours, same fonts, same borders. The format *is* the product.
- **Import from any spreadsheet** — finds the header row on its own, scores the
  columns against a synonym list, and reads amounts in whatever shape they arrive
  (`ZMW 8 750`, `1.240.000,50`, `(1,234.00)`). It always shows you a preview first,
  because auto-detection shouldn't be trusted silently.
- **Real Excel out, not a CSV pretending** — formulas, merges, print setup, logo.
  Amount cells are always numbers, never text.
- **Measured pagination** — a ledger narration is free text, so a fixed rows-per-page
  is wrong by construction. The renderer lays every row out in an offscreen probe,
  reads the real heights, and fills each page against the printable area.
- **Auto-update over GitHub Releases** — proven end to end: I publish, the banner
  appears on their PC, they click, it's done. No more emailing installers.
- **Every ISO currency**, with the right subunit, decimals and digit grouping.

Electron · Node · ExcelJS · offscreen Chromium for PDF · NSIS installer

**[→ Download the latest release](https://github.com/AkashSharma007-Dev/Invoice-generator-releases/releases/latest)**

---

### Din 45 — MSME payment-compliance tracker

A web app that flags which supplier invoices are about to cross India's statutory
45-day payment limit, and what that will cost the buyer under Section 43B(h).

Pure domain engine with a full test suite, spreadsheet import, an internal dashboard,
and a public calculator that deliberately stores nothing — no account, no upload,
nothing written to a database. That promise was the whole point of it.

Next.js · React · TypeScript · Prisma · Tailwind · Vitest

*Private repo. Happy to walk through it.*

---

## What I work with

| | |
|---|---|
| **Build** | JavaScript / TypeScript, Node, Electron, Next.js, React |
| **Data** | Excel & CSV pipelines (ExcelJS, SheetJS), Prisma, SQLite/Postgres |
| **Output** | PDF generation, print-exact layout, real .xlsx workbooks |
| **Automation** | Airtable, Make — for the jobs that don't deserve a codebase |

---

## How I work

- **I ask what the current process is before proposing to replace it.** Usually the
  spreadsheet is already correct and just miserable to operate. That's a smaller,
  better project than a rewrite.
- **The existing format is the specification.** If your document has gone out to
  clients for six years, it doesn't get redesigned because I'd have made different
  choices. It gets rebuilt exactly, minus the bugs.
- **I'd rather tell you a project is a bad idea than take the money.** I've killed
  one of my own for exactly that reason.
- **Small and finished beats large and eighty percent.**

---

## Reach me

Something in your business running on a spreadsheet held together with hope?
That's the shape of problem I like.

**akashsharma.htb@gmail.com**
