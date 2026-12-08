/* ============================================================
   NovaPans — the Marketing tab's copy: the post-purchase survey,
   the review prompts and every automated email, in one editable place.
   The portal stores edits in the browser; Download hands the whole set
   to whatever sends them.
   ============================================================ */
window.NPMKT = {
  trustpilot: "https://www.trustpilot.com/evaluate/www.novapans.com",
  threshold: 4,
  survey: [
    { id: "heard", q: "How did you hear about us?", type: "choice", options: ["YouTube", "Google", "Instagram", "Facebook", "Etsy", "Amazon", "A friend", "Other"] },
    { id: "liked", q: "What did you like?", type: "text" },
    { id: "change", q: "What would you change?", type: "text" },
    { id: "stars", q: "How would you rate your handpan?", type: "stars" }
  ],
  emails: [
    {
      id: "welcome",
      group: "Subscriber",
      name: "Welcome, from David",
      when: "Immediately after someone joins the list",
      subject: "Your handpan questions, answered by a person",
      body: "Hi {{ first_name }},\n\nDavid here, the one who hammers and tunes these. Thanks for joining the list — no drumroll, no daily emails, just the occasional note when something is worth your time.\n\nIf you are still choosing: every pan is tuned by hand here in the workshop, 9 or 12 notes, 432 or 440 Hz, and shipping is free worldwide. Reply to this and I will answer myself, usually the same day.\n\n— David\nNovaPans Handpans"
    },
    {
      id: "order",
      group: "Order",
      name: "Order confirmation",
      when: "The moment an order is paid",
      subject: "Your handpan is in the workshop — order {{ order_number }}",
      body: "Hi {{ first_name }},\n\nThank you. Order {{ order_number }} is with us and on the bench.\n\nWhat you chose:\n{{ line_items }}\n\nBuild time is 2 to 3 weeks, then 7 to 14 days in transit, free worldwide. Customs duty sits with the buyer in some countries. I will write again the day it ships, with tracking.\n\nIf anything about scale, finish or tuning was not what you meant, reply now and we change it before the first hammer falls.\n\n— David\nNovaPans Handpans"
    },
    {
      id: "shipped",
      group: "Order",
      name: "Shipped with tracking",
      when: "When the parcel is handed to the carrier",
      subject: "On its way — order {{ order_number }}",
      body: "Hi {{ first_name }},\n\nYour handpan left the workshop today.\n\nTracking: {{ tracking_url }}\n\nIt travels in its case, tuned and played before it was packed. Two things worth doing in the first week: let it come to room temperature before you play it if it arrives cold, and keep it out of the boot of a hot car.\n\n— David\nNovaPans Handpans"
    },
    {
      id: "delivered",
      group: "Review",
      name: "Delivered, two days later",
      when: "2 days after delivery scans as complete",
      subject: "How does it sound?",
      body: "Hi {{ first_name }},\n\nTwo days in, so it has probably had its first proper play.\n\nOne question, and it takes under a minute: how did we do?\n\n{{ survey_url }}\n\nIf it is five stars to you, there is a second place it genuinely helps us — Trustpilot, where people who have never heard of us go looking:\n\n{{ trustpilot_url }}\n\nAnd if something is not right, reply to this first. I would rather fix it than read about it.\n\n— David\nNovaPans Handpans"
    },
    {
      id: "survey",
      group: "Review",
      name: "The survey itself",
      when: "The thank-you page, straight after checkout",
      subject: "Three questions, one minute",
      body: "How did you hear about us? {{ answer_heard }}\nWhat did you like? {{ answer_liked }}\nWhat would you change? {{ answer_change }}\nRating: {{ answer_stars }} of 5\n\nRule of the house: 4 and 5 stars get the Trustpilot link at the end, 1 to 3 stars get a private reply from David within a day and no public prompt."
    },
    {
      id: "winback",
      group: "Subscriber",
      name: "Quiet for three months",
      when: "90 days after the last order or open",
      subject: "Something new on the bench",
      body: "Hi {{ first_name }},\n\nIt has been a while. Two things happened since: a new batch of finishes, and the scale pages on the site finally explain every tuning in plain words — worth a look even if your pan is already at home.\n\nNo discount code in this one. If you want the honest price, it is on the site, and it is the same for everyone.\n\n— David\nNovaPans Handpans"
    }
  ]
};
