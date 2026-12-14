# AI document quick check

A small demo. Paste short AI documents and see which of 5 items from ISO/IEC 42001 are written down.

**Result for each item:** Found, Please check, or Missing, with the sentence and the clause number.

## Try it
Open `index.html` in a browser, press **Load example**, then **Check my documents**.
The example clinic is made up (see `example-documents.txt`).

## How it works
It searches each sentence for key words. A matching sentence with words like "not" or "yet" is marked **Please check**.
Everything runs in your browser. No AI model, no server.

## Limits
Not an audit or certification. Key word search can miss things or be wrong. Only 5 items. "Found" does not mean the work is good enough.

Built with AI assistance.
