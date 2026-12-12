# Job Card (AI assistant): concept MVP for Urban Company repeat bookings

**Live app (open this):** https://jobcard-uc-mvp.github.io/Urbancompany-MVP-Job-card/web.html

A concept prototype for a product case study on repeat bookings within 90 days (R90). It is **not** the Urban Company app and is not affiliated with it. Nothing is booked, paid, messaged or stored.

## What it does

A customer describes a home-service job in their own words ("two ACs making a noise", "wife needs a facial and waxing"). The app reads the message, fills in what it can, asks only what changes the scope or the price, and produces a **Job Card**:

- **Say it:** type or speak the need.
- **See it:** a card with the exact job, one price, what is included, what is not, and the time it takes.
- **Share it:** the card can be shared with a family member to agree on the job.
- **Book it:** the card is what the customer carries into booking. This prototype never books or contacts anyone.
- **Build a package:** on the Job Card text screen the customer can also pick standard services from AC, cleaning and salon and add them into one package.
- **Support icons:** call and chat icons on the Job Card page and the booking confirmation page. They are simulated and only explain what the real app would do. No call or message is made.
- **Photo or video (optional):** AC and cleaning jobs let a customer add a photo and a short video. Both stay on the device, nothing is uploaded, and they show on the Job Card.
- **See prices:** a collapsible section at the bottom of the questions page shows the price of only the items the customer has picked (AC service, home cleaning, salon, spa, hair and waxing), so a customer can check them before asking for the Job Card. Every service choice also shows its price next to the i icon. Both read the same price tables the Job Card uses.
- **Included and not included (i icon):** every service on the questions page, in the choices and in the price list, has an i icon that opens what is included, what is not, and about how long it takes. A customer sees this before the Job Card is created. All included and not-included wording is example text written for the prototype, not taken from the Urban Company app, and every panel and the Job Card say so with a small label.
- **Booking cart:** the customer can add several jobs into one booking. Jobs are numbered, each lists its chosen services as bullets with the price of each (home cleaning add-ons included), and the count is of services, not categories. Once there is more than one job, simple text links on the Your booking page open a combined Job Card or share it.
- **Confirm before booking:** the Job Card has an **Accept** button that must be tapped before "Continue to booking". The included and not-included text and the "How this is priced" text open and close from dropdowns, so the card stays light.
- **Itemised everywhere:** the address and booking page, the confirmation page and the shared card all list each service with its own price, including optional add-ons, as bullets.
- **Price breakdown (₹ icon):** on the questions page, every option whose price is a range has a ₹ icon that opens what the range is made of (for example foam jet price by number of ACs, sofa price by seat count, home cleaning price by furnishing). Home size and furnishing choices also show a price and an i icon. The ₹ and i icons sit in one column at the right of the row so service names stay readable.
- **One price in See prices:** once a customer has picked a specific option (for example Threading, then Neck), See prices shows only that one price, not the general range as well.
- **Gas refill shows Estimate:** because the gas price can go up or down with the gas actually filled, the Job Card tags it Estimate (Medium certainty), not Fixed.
- **Time slot page is itemised:** a job with several services lists each service with its price under the job title on the time slot page too.
- **Our promises:** the list on the Job Card and booking page includes "No questions asked claim" (copied from the Urban Company app for the concept, not provided by the prototype).
- **After-job question (preview):** the confirmation page asks "Did you need everything on this card?" with Yes or No, some were extra. It is a preview of a real-test measure for the not-nudging guardrail. Nothing is sent or stored.
- **Choose your professional (sample):** on the Job Card page the customer picks Same as last time, Best available, or Choose to see a sample list. Each professional in the list has a small illustrated avatar (not a real photo) so they are easy to tell apart. The names, ratings and job counts are made-up examples. A purple NEW tag marks the Choose option and the Share with my circle button.
- **Pinned Start over button:** on the booking confirmation page the Start over button stays fixed at the bottom of the screen, like the buttons on the Job Card page.
- **Reminder preview (Phase 2):** the customer can pick a gap and add one line for next time, or skip. It is a simulated preview. Nothing is scheduled, messaged or stored.
- **Example starters:** the Describe screen offers four one-tap examples (two ACs making a noise, deep clean a 3 BHK flat, haircut at home, service for a split AC). A women's haircut request ticks Hair studio for women and Cut & trim automatically.
- **Two services from different categories:** a message like "AC service and a haircut for me" is split by service. The questions page then shows **1/2**, the customer taps **Next** to reach **2/2**, and one combined Job Card is built at the end. Each part of the message is read by the same AI and rule reader.
- **Clear service sections:** when several services are picked in one category, each gets a header bar ("Service 1 of 2", with a Done or "n to answer" badge) so the customer can see when one service is finished and the next starts.
- **AI live capsule:** a small capsule at the top right of the questions page is green when the AI read the message and grey when the built-in rules reader was used instead.
- **City:** the prototype is set to Ahmedabad, India. All prices are examples.
- **Phone and website views:** on a phone the page is a full-screen app. On a laptop (1024 px wide or more) it becomes a website layout with a wide content area and the menu bar at the bottom. At every width the instructions sit behind a **How to try** button (top right) that opens a popup, and the popup opens once when the page loads.
- **Salon and spa ranges explained:** where a customer must pick a range (Luxe or Prime for women, Royale or Prime for men), each option is a box showing the range name, "Starts from" price and a one-line message. Where the range has brands or oils, an i icon on the box shows a dummy photo and the brand (or oil) names. Spa for men has no i icon.
- **Hover on laptop, tap on phone:** every i icon shows its info card when the mouse hovers over it on a laptop, and opens on tap on a phone or tablet. Each card starts with a labelled **Dummy photo** placeholder to show where a real service photo would go. No real Urban Company photos are used.

The prototype covers **255 services** across three categories: **AC service and repair**, **Home cleaning**, and **Salon and spa at home** (men and women).

## Rules this MVP follows

- Customer side only. No discounts, coupons, memberships or price changes. Nothing about professional earnings or management.
- It does not book services, message Urban Company or professionals, or act on any account.
- It does not scrape Urban Company. It works from what the customer types and from public information only.
- No personal documents or identifiers are asked for. The page asks users not to type personal details.

## Where the prices come from

All prices are **typed in by hand from the public Urban Company app** and stored as fixed tables in the page. The AI never produces a price. Prices were checked against the three price sheets used to build the tables (salon and spa, AC, cleaning).

- Salon and spa: one fixed price per service and option.
- AC: foam jet service by number of ACs (1 to 9), gas refill, installation and uninstallation (split or window), and an inspection visit fee by fault for repairs. Repairs are quoted after inspection. The gas refill price carries a note that it can go up or down with the gas actually filled. When a job mixes fixed and inspection work, the Job Card shows the fixed price and the visit fee as two separate prices.
- Cleaning: full home by home type, size and furnishing; bathrooms (1 to 6); kitchen; chimney; fridge; small appliances; mini services; sofa, carpet, dining table, mattress and other furniture.
- Where Urban Company shows "starts at" because options are still to be chosen, the Job Card only shows a price after every option is chosen, so the price is always final.
- Anything that is an assumption is labelled on screen as an assumption.

## How the AI is used

1. A rule-based reader looks at the message first and fills the obvious fields.
2. An AI model (Groq, `openai/gpt-oss-20b`, with `gpt-oss-120b` as backup) reads the same message into the same fields.
3. The page **checks every AI answer against fixed lists** and throws away anything that is not on a list. Prices always come from the tables, never from the AI.
4. If the AI is unavailable or the limit is reached, the page quietly uses the rule-based reader alone.

The typed message is sent to Groq through a small proxy. The API key is held on the server side (a Cloudflare Worker secret) and never reaches the browser. Each page session stops after 25 AI calls, and the Worker allows 60 per visitor per hour.

## Files

| File | What it is |
|---|---|
| `web.html` | The live app (GitHub Pages). Built from the MVP page plus a bridge to the Worker. |
| `worker.js` | Cloudflare Worker: a small proxy that calls Groq so the key stays secret. |
| `build_web.py` | Rebuilds `web.html` from the MVP page. |
| `index.html`, `app.py`, `build.py`, `requirements.txt` | An older, optional Streamlit version of the prototype. It is **not** the submitted app and may be behind `web.html`. |

## Testing

- 200 natural-language messages (AC 30, cleaning 100, salon and spa 70, with spelling and wording variations) were run end to end on the built-in rules reader: **200 of 200** selected every expected option.
- The same 200 messages were also run on the live page with the real AI, auto-filling the remaining questions and generating the Job Card: **200 of 200** passed and all 200 produced a Job Card. About one in five AI calls failed under heavy load (rate limits), and the app fell back to the rules reader and still passed.
- The AI's answers are checked against fixed lists, which fixed wrong gender and wrongly added services in testing.
- 228 salon and spa menu items were each typed by name and checked.
- The two-service flow (for example AC plus haircut, or cleaning plus salon plus AC) was tested for the 1/2, 2/2 steps and the combined Job Card.

## Known limits

- Concept prototype: prices were typed from the public app on a set date and can drift from the real app.
- Voice dictation depends on the browser allowing the microphone.
- Cleaning: washing machine, oven and hob cleaning are not in the price sheet, so they are not offered. A 1 BHK bungalow and 1 or 2 seater sofas are not offered either.
- The free AI tier has limits. When they are hit, the rule-based reader takes over, which is less flexible but never breaks the app.
