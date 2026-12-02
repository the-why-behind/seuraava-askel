"""English texts: prompts, theory, encouragement, LinkedIn and networking."""

LANGS = {
    "English": "in English",
    "Finnish": "in Finnish",
    "Swedish": "in Swedish",
    "Same as the original": None,
}


def _lang(key: str, source: str) -> str:
    return LANGS[key] or f"in the same language as {source}"


def _fill(text: str, placeholder: str) -> str:
    text = (text or "").strip()
    return text if text else placeholder


# ---------------------------------------------------------------- CV

def prompt_resume(resume: str, lang_key: str) -> str:
    lang = _lang(lang_key, "the original CV")
    body = _fill(resume, "[PASTE YOUR CV TEXT HERE OR ATTACH THE FILE TO THE CHAT]")
    return f"""You are an experienced career consultant. Help me improve my CV. We'll work in three steps – please don't skip ahead.

STEP 1. ASSESSMENT
Rate my CV on a scale of 0–100. Give me:
- an overall verdict in one or two sentences
- 3–5 strengths
- 3–6 specific areas to improve (for example duties instead of results, missing numbers, weak verbs, irrelevant content, layout).

STEP 2. FOLLOW-UP QUESTIONS USING THE XYZ FORMULA
Ask me 5–8 questions that will help rewrite my achievements using the XYZ formula: "Accomplished [X], as measured by [Y], by doing [Z]".
Ask about concrete results, numbers and scale (people, money, deadlines, percentages), as well as the tools and methods I used. Tie each question to a specific job or bullet point in my CV. Add a short example answer to each question.
After asking the questions, STOP and wait for my answers.

STEP 3. NEW CV IN THE HARVARD FORMAT
Once I've answered, rewrite my CV {lang} following the Harvard resume template:
- header: name, with contact details on one line below it (city · phone · email · LinkedIn)
- sections: Education → Experience → Leadership & Activities (if any) → Skills & Interests; if I have more than three years of work experience, put Experience first
- for each role: organisation and location, then job title and dates on the next line, followed by 2–5 bullet points
- every bullet starts with a strong action verb, with no personal pronouns; use the XYZ formula wherever the information allows
- reverse chronological order, everything on one page, no photo, age or marital status
- DO NOT invent facts or numbers. Use only my CV and my answers. If a number is missing, phrase the bullet without it.
Finally, list anything I should double-check or add myself.

MY CV:
\"\"\"
{body}
\"\"\""""


def prompt_resume_refine(wish: str) -> str:
    w = _fill(wish, "[WRITE WHAT YOU'D LIKE TO CHANGE – e.g. condense to one page or emphasise project management]")
    return f"""Please revise the CV you just wrote: {w}.
Keep the Harvard format, the language of the CV and the same principles: bullets start with action verbs, no invented facts or numbers, one page maximum."""


# ---------------------------------------------------------------- JOB AD

def prompt_keywords(vacancy: str, resume: str) -> str:
    vac = _fill(vacancy, "[PASTE THE FULL JOB AD HERE]")
    cv = (resume or "").strip()
    cv_block = f"\n\nMY CV:\n\"\"\"\n{cv}\n\"\"\"" if cv else ""
    items = [
        "Who they are really looking for: 1–2 sentences.",
        "Professional skills and knowledge – mark each as required or nice to have.",
        "Tools, technologies and certifications – marked the same way.",
        "Interpersonal and other transferable skills.",
        "Exact phrases from the ad worth repeating word for word in my CV so it gets through applicant tracking systems (ATS).",
    ]
    if cv:
        items.append("Compare the ad with my CV: which keywords are already there, which are missing "
                     "and where I could honestly add them.")
    items.append("3–4 tips on tailoring my CV to this specific role.")
    task = "\n".join(f"{i}. {t}" for i, t in enumerate(items, 1))
    return f"""You are a recruiter and career consultant. Analyse the job ad below and help me tailor my CV to it.

{task}

Write the terms exactly as they appear in the ad. Write the explanations in English.

JOB AD:
\"\"\"
{vac}
\"\"\"{cv_block}"""


def prompt_letter(vacancy: str, resume: str, lang_key: str) -> str:
    vac = _fill(vacancy, "[PASTE THE FULL JOB AD HERE]")
    cv = (resume or "").strip()
    cv_block = f"\n\nMY CV:\n\"\"\"\n{cv}\n\"\"\"" if cv else ""
    lang = _lang(lang_key, "the job ad")
    skip = "\nDon't ask about things that are already clear from my CV – dig deeper instead." if cv else ""
    return f"""You are a career consultant. Help me write a cover letter for the job ad below. We'll work in two steps.

STEP 1. QUESTIONS
First, ask me 5–7 questions. Be sure to ask:
- why this particular company and role interest me (motivation)
- where I have worked before and what I did there
- which of the skills in the ad I have, with concrete examples
- what results or value I could bring to the company
- 1–2 questions about the specifics of this role.{skip}
After asking the questions, STOP and wait for my answers.

STEP 2. THE LETTER
Based on my answers, write a cover letter {lang}, 220–350 words long:
- greeting (if the recruiter's name isn't known, use a neutral one)
- hook: which role I'm applying for and what draws me to this company in particular
- 2–3 pieces of evidence of relevant experience with results, ideally in numbers, linked to the requirements in the ad
- the value I will bring
- a closing that suggests a conversation, and a signature.
The tone is lively and confident – not stiff, not flattering. Use the keywords from the ad naturally.
DO NOT invent facts. If something is missing, leave a placeholder in [square brackets].

JOB AD:
\"\"\"
{vac}
\"\"\"{cv_block}"""


def prompt_interview(vacancy: str) -> str:
    vac = _fill(vacancy, "[PASTE THE FULL JOB AD HERE]")
    return f"""Help me prepare for a job interview for the role below.
1. List 8–10 likely interview questions: about motivation, experience and professional skills, plus behavioural questions ("Tell me about a time when…").
2. Let's practise together: ask one question at a time, wait for my answer, then give short feedback (what was good, what could be better, and how to answer using the STAR method). Then move on to the next question.
3. Finally, suggest five good questions I can ask the employer.

JOB AD:
\"\"\"
{vac}
\"\"\""""


def prompt_support(feeling: str, applied: int, interviews: int) -> str:
    f = _fill(feeling, "[DESCRIBE HOW YOU'RE FEELING AND WHAT FEELS HARDEST RIGHT NOW]")
    return f"""You are a warm, calm and honest career coach. I'm looking for a job.
My progress so far: applications sent – {applied}, job interviews – {interviews}.
Reply to me in English, 100–170 words. Acknowledge my feelings without drama or clichés, point out my real progress and suggest 1–3 small, doable steps for today.

How I'm feeling right now: {f}"""


# ---------------------------------------------------------------- THEORY

THEORY = [
    ("The XYZ formula: how to write about your achievements", """
The formula was popularised by Laszlo Bock, Google's former head of people operations: **"Accomplished [X], as measured by [Y], by doing [Z]"**. X is the result, Y the measurable indicator and Z what you did.

> ❌ Responsible for the company's social media.
> ✅ Grew Instagram reach by 40% in six months by launching weekly content series and collaborations with micro-influencers.

> ❌ Worked with customers.
> ✅ Cut customer response time from 24 to 4 hours by introducing reply templates and a ticket queue in Zendesk.

**Where to find numbers:** money (saved, earned), time (faster, ahead of schedule), volume (customers, orders, team size), quality (fewer errors, higher ratings), ranking (best out of N).

An estimated number is better than none, but it has to be honest – you may be asked to explain it in an interview.
"""),
    ("The Harvard CV format", """
A clean, one-page template recommended by Harvard's career services to students and recent graduates. It's valued for readability: a recruiter can find the essentials in seconds.

- **Header:** your name centred, with contact details on one line below: city, phone, email, LinkedIn.
- **Sections:** Education → Experience → Leadership & Activities → Skills & Interests. With substantial work experience, Experience comes first.
- **Each role:** organisation and location on one line, job title and dates on the next, followed by 2–5 bullet points.
- **Bullets** start with an action verb and no personal pronouns. Past roles are written in the past tense.
- **Layout:** one font, 10–12 pt, no tables, icons or columns, reverse chronological order.
- **Leave out:** photo, age and marital status. This is US practice. In Finland a photo on a CV is fairly common, but it isn't required.
"""),
    ("Strong action verbs", """
The verb at the start of a bullet shows your role. Weak phrases such as "participated in", "was responsible for" or "assisted with" hide the result.

- **Leadership:** led, launched, organised, coordinated, mentored
- **Results:** increased, reduced, accelerated, saved, exceeded
- **Building:** developed, designed, implemented, automated
- **Analysis:** researched, assessed, identified, forecast
- **Communication:** negotiated, presented, trained, persuaded
"""),
    ("Keywords and applicant tracking systems (ATS)", """
Many companies process applications in an applicant tracking system (ATS). The system looks for matches with the job requirements, and recruiters often search for candidates by keyword themselves.

- Repeat the wording of the ad exactly when it's true for you: "project management", not "ran projects"; "Excel", not "spreadsheets".
- Spell out abbreviations at least once: "Search Engine Optimisation (SEO)".
- Keep the layout simple: no tables, columns, text inside images, headers or footers. Use .docx or a text-based PDF.
- Use standard section names: "Experience", "Education", "Skills".
- Don't list keywords just to beat the filter – in the end a person reads your CV.
"""),
    ("The cover letter", """
A cover letter answers the question "why you, and why here" – it doesn't repeat your CV.

1. **Hook:** which role you're applying for and what specifically interests you about the company (product, mission, recent news).
2. **Evidence:** 2–3 achievements directly linked to the requirements, ideally in numbers.
3. **Value:** what you will do for them in the first few months.
4. **Closing:** readiness to talk, thanks and contact details.

The right length is 250–400 words, one page at most. Address the reader by name if you can find it. Write a separate version for every role – a generic letter is spotted immediately.
"""),
    ("Common CV mistakes", """
- Listing duties instead of results ("responsible for…").
- More than two pages, or old, irrelevant experience in too much detail.
- Typos and inconsistent date formats. Read it aloud or ask a friend to check.
- An unprofessional email address or broken links.
- The same CV for every application. At least adjust the profile summary and the order of bullets.
- Generic adjectives without evidence: "stress-resistant, sociable".
- Lies: they come out faster than you'd think.
"""),
    ("Job interviews: the STAR method", """
Answer behavioural questions ("Tell me about a time when…") using the STAR structure:

- **S – Situation:** a brief description of the context.
- **T – Task:** what your task was.
- **A – Action:** what you personally did. This is the most important part.
- **R – Result:** how it turned out, ideally in numbers, and what you learned.

Prepare 5–6 stories in advance: a success, a failure, a conflict, leadership, a difficult task and fast learning. One story often fits several questions.

Prepare your own questions too: "What does success look like in this role after six months?", "What challenges is the team facing right now?", "What are the next steps in the process?".
"""),
    ("The job search funnel and follow-ups", """
- Job searching is a funnel: only some of many applications lead to an interview. Consistency matters more than perfection.
- Set weekly goals for things you control ("8 applications, 2 messages to contacts"), not for outcomes ("get an offer").
- If you haven't heard back in 7–10 days, it's fine to send the recruiter a short follow-up. Note the date in the "Next step" column of your application tracker.
- Network: a significant share of roles are filled through referrals. Reach out to former colleagues and alumni of your school on LinkedIn.
- Send a thank-you note within 24 hours of an interview.
"""),
    ("When rejections come", """
Rejections are part of job searching, even for very strong candidates. Often the reason has nothing to do with you: the role was filled internally, the budget changed, or the chosen person had rare experience.

- Separate yourself from the outcome: a rejection is about the fit for this particular role, not your worth.
- If you got as far as an interview, politely ask for feedback.
- Track the things you control: applications sent, preparation, new contacts.
- Take breaks. Burnout during a job search is real, and rest is part of the strategy.
- Talk to someone: a friend, a mentor or an AI (you'll find a support prompt on the Progress tab).
"""),
]

# ---------------------------------------------------------------- ENCOURAGEMENT

SUPPORT = [
    "Every application is a step forward, even if you haven't heard back yet.",
    "A rejection is about fit, not about your worth.",
    "You're doing more than you realise. Look how many boxes you've already coloured in.",
    "A small step today beats a perfect plan for tomorrow.",
    "Rest is part of the strategy. It's okay to take a break and come back later.",
    "Strong candidates get rejections too. You're in the game, and that's what matters.",
    "Only compare yourself with who you were yesterday.",
    "Your persistence is already an achievement.",
]


# ================================================================ LINKEDIN AND NETWORKING

PROFILE_GUIDE = """
Recruiters search LinkedIn for candidates by keyword, so your profile works like a CV that is always open. Go through these points in order.

**1. Profile photo and background image**
- A clear, well-lit photo of your face, a friendly expression and a calm background. It can be casual as long as it's sharp.
- For the background, use an image related to your field or a simple graphic with your job title and specialism.

**2. Headline**
The headline appears under your name in search results, which makes it the most important line on your profile. "Job seeker" or "Open to work" alone doesn't say what you can do.
- Formula: **role | specialism | value you bring**
- Example: *Risk Management Specialist | Credit Risk & Regulatory Reporting | Making risk understandable for decision-makers*
- Use the words a recruiter would search for to find someone like you.

**3. About**
3–5 short paragraphs. Unlike in a CV, here you write in the first person.
1. Who you are and what field you work in.
2. What you're good at. Weave in your most important keywords naturally.
3. 2–3 achievements in numbers (the XYZ formula works here too).
4. What you're looking for next.
5. An invitation to get in touch, plus your email address.

**4. Experience**
- Use the same results-focused bullets as in your CV.
- Write your job title the way people search for it (for example *Data Analyst*, not an internal company title).
- Link each job to the company's LinkedIn page so the logo appears on your profile.

**5. Skills**
- Add the skills that keep coming up in ads for the roles you want, and pin the most important ones to the top.
- Ask colleagues to endorse your key skills.

**6. Open to Work**
The setting has two visibility options:
- **Recruiters only:** the discreet option. Other members don't see a frame, and LinkedIn tries to hide the signal from recruiters at your current employer.
- **All LinkedIn members:** a green #OpenToWork frame is added to your profile photo. According to LinkedIn's own data published in 2020, members using the frame received on average 40% more InMails from recruiters.

Also fill in your target roles, location, workplace type (on-site, hybrid, remote) and start date.

**7. Other details**
- Customise your profile URL to *linkedin.com/in/firstname-lastname* and add it to your CV.
- Location: your city or region, since recruiters filter searches by location.
- Languages, certifications and courses.
- **Featured:** a portfolio, article, presentation or project outcome.
- **Second language:** you can create a version of your profile in another language. Many recruiters in Finland work in English, so an English version is often useful. Note, however, that recommendations appear only in your profile's primary language.
- **Recommendations:** 2–3 recommendations from managers or colleagues make your profile more credible (see the Recommendations tab).
"""


def prompt_profile(cv: str, target: str) -> str:
    c = _fill(cv, "[PASTE YOUR CV OR YOUR CURRENT LINKEDIN PROFILE TEXT HERE]")
    t = _fill(target, "[YOUR TARGET ROLE, e.g. risk management specialist]")
    return f"""You are a LinkedIn expert and career consultant. Help me improve my LinkedIn profile so recruiters can find me. My target role: {t}.

Please do the following:
1. Three headline options using the formula "role | specialism | value". Use the search terms a recruiter would use to find someone like me.
2. An About section in the first person, 3–5 short paragraphs: who I am, what I'm good at, 2–3 achievements in numbers, what I'm looking for and an invitation to get in touch.
3. 3–4 results-focused bullets for each job (XYZ formula: "Accomplished [X], as measured by [Y], by doing [Z]").
4. A list of 15 skills I should add. Mark the five most important.
5. Three ideas for the Featured section.
DO NOT invent facts or numbers. If information is missing, ask me or leave a placeholder in [square brackets].
Write the profile texts in the same language as the material below unless I ask otherwise.

MATERIAL:
\"\"\"
{c}
\"\"\""""


POSTS_GUIDE = """
Posting and commenting regularly keeps you visible to your network and shows your expertise in practice. One post a week is plenty.

**Seven post ideas**
1. **Say you're looking for work:** what you're good at, what kind of role you want, where, and how others can help. Ask people to share the post.
2. **A project story:** problem → what you did → result in numbers → what you learned.
3. **What I learned:** a course, certification or book, and three concrete takeaways.
4. **Your take on industry news:** a short summary and your own reasoned opinion.
5. **A thank-you:** highlight a colleague, mentor or team and what you learned from them.
6. **Your job search journey:** an honest, constructive observation, such as what interviews have taught you.
7. **A tips list from your field:** "5 things I wish I'd known when I started".

**What makes a post work**
- The first two lines decide everything, because they're shown before the "…more" link. Open with an interesting claim, a number or a question.
- Write short paragraphs with a blank line between them.
- End with a question that invites comments.
- Use 3–5 relevant hashtags (#riskmanagement, #data, #jobsearch).
- An image, chart or PDF carousel draws more attention.
- Leave thoughtful comments on other people's posts. It's the easiest way to get noticed even when you're not posting yourself.

**Avoid**
- criticising former employers or recruitment processes
- long posts without structure
- confidential information about your workplaces.
"""


def prompt_posts(role: str, topic: str) -> str:
    r = _fill(role, "[YOUR PROFESSION OR TARGET ROLE]")
    t = _fill(topic, "[A TOPIC OR EXPERIENCE YOU WANT TO WRITE ABOUT – or leave blank]")
    return f"""You are a LinkedIn content expert. I'm a {r} looking for a new job.
1. Suggest seven post ideas that showcase my expertise and help recruiters find me. Note the goal of each idea.
2. Then write a ready-to-publish post on this topic: {t}.
Requirements for the post: 120–200 words, the first two lines spark curiosity, short paragraphs, a question for readers at the end and 3–5 hashtags.
The tone is expert and authentic, not salesy. Don't invent facts: if you need details, ask me first."""


CONNECT_GUIDE = """
**Key limits:** a connection request note can be at most 200 characters. On a free account you can also add a personal note to only a few connection requests per month (LinkedIn's help pages mention 3–5). So save them for the people who matter most.

**For everyone else, use a two-step approach:** send the connection request without a note, and write your actual message once the request has been accepted. Then there's no length limit.

**A good note**
- says why you're contacting this particular person (shared field, a post, an event, the company)
- is short and personal
- doesn't immediately ask for a job or a referral.

All the templates below fit within 200 characters once the bracketed parts are filled in briefly.
"""

CONNECT_TEMPLATES = [
    ("To a professional in your field",
     "Hi [First Name], I work in [field] and have enjoyed your posts on [topic]. I'd be glad to connect and follow your insights."),
    ("To a recruiter",
     "Hi [First Name], I noticed you recruit for [Company]. I'm a [Your Role] open to new opportunities and would be glad to connect."),
    ("To an employee at your target company",
     "Hi [First Name], I'm very interested in [Company]. Would you be open to a short chat about what it's like to work there?"),
    ("After an event",
     "Hi [First Name], great to meet you at [event] and thanks for the chat about [topic]. Let's stay in touch!"),
    ("To a fellow alumnus",
     "Hi [First Name], I see we're both [School] alumni. I'd love to connect and hear about your path in [field]."),
]

FOLLOWUP_TEMPLATE = (
    "Message after your request is accepted",
    """Hi [First Name],

Thank you for connecting! I'm a [Your Role] with experience in [area of expertise], and I'm currently looking for my next opportunity in [field].

If there are any current or upcoming openings at [Company] where my background could be a fit, I'd be happy to discuss further. I've attached my CV for reference.

Best regards,
[Your Name]""",
)

RECO_GUIDE = """
A LinkedIn recommendation is a public statement about your skills, and recruiters read it like a reference given in advance.

**Who to ask**
- people who have seen your work up close: a manager, colleague, client, partner or someone you managed
- ideally soon after a shared project, while memories are fresh.

**How to ask**
1. **Ask personally first** by message or face to face, and send the official request on LinkedIn only after they've said yes.
2. **Say what you'd like highlighted:** 2–3 skills or one specific project. That makes the recommendation easy to write and on point.
3. **Offer help:** you can send a few notes about your projects together.
4. **Offer to write a recommendation in return.**
5. **Say thank you** once the recommendation is published.

**How to do it on LinkedIn:** open the person's profile → *More* → *Request a recommendation*. Choose how you know each other and what your position was at the time, and add a personal message. You can request one recommendation per position from the same person.

**Tip:** start by writing a recommendation for someone you've worked well with. Many people return the favour.
"""

RECO_TEMPLATE = (
    "Recommendation request",
    """Hi [Name],

I hope you're doing well. Working with you on [project] was a real highlight for me – I especially appreciated [what you valued, e.g. your approach to problem-solving].

I'm currently updating my LinkedIn profile, and a recommendation from you would mean a lot. Would you be willing to write a short one? It could mention, for example, [skill 1] and [skill 2], or how [specific result].

I'd be happy to write a recommendation for you in return – just let me know what you'd like me to highlight. If it helps, I can also send a few notes about our projects together.

Thank you in advance!
[Your Name]""",
)

REFERRAL_GUIDE = """
A referral means that an employee of a company recommends you for an open role, usually through the company's internal system or a direct message to the recruiter.

**Why it's worth it**
- A referred application stands out: the recruiter gets a signal from a trusted source and often looks at it sooner than usual.
- In Finland people talk about the **hidden job market** (*piilotyöpaikat*): many roles are filled through networks before a public ad, or without one at all.
- Many companies pay employees a referral bonus, so your request can benefit the referrer too.

**Who to ask**
1. former colleagues and managers who now work at the target company
2. friends and acquaintances who work there
3. alumni of your school
4. people working in the same team or role as the job you're applying for
5. second-degree connections: ask a mutual contact to introduce you.

**Where to find them**
- LinkedIn: the company page → *People*. Filter by school, location or role, and check your own 1st- and 2nd-degree connections first.
- alumni networks, trade unions and professional associations
- industry events, meetups and recruitment fairs
- Slack, Discord and other online communities in your field.

**How to ask**
1. **Pick a specific open role** and have the link ready. A vague "could you refer me for something?" is hard to act on.
2. **Build a connection before asking** if you don't know each other well: first ask for a short, 15-minute chat about the company and the team.
3. **Make it easy:** send the link to the ad, your CV and a 2–3 sentence summary of why you're a good fit.
4. **Give them an easy way to say no:** "I completely understand if this doesn't work for you."
5. **Thank them and let them know the outcome,** even if you don't get the job.

**When**
Ideally, ask for the referral before you apply yourself. At many companies a referral is only recorded if it comes through the employee before the candidate's own application.

**Avoid**
- asking a complete stranger for a referral in your very first message
- sending the same message to dozens of people
- pushing if you don't hear back. One polite reminder after a week is enough.
"""

REFERRAL_TEMPLATES = [
    ("To an acquaintance or former colleague",
     """Hi [Name],

I noticed that [Company] is hiring for a [Role]: [link to the job ad]. It looks like a great fit for me because [1–2 sentences: your matching experience and skills].

Would you be open to referring me for the role? I've attached my CV and a short summary to make it as easy as possible for you.

I completely understand if it's not a good time. Thank you either way!
[Your Name]"""),
    ("To a new contact: start with a chat",
     """Hi [First Name],

Thanks for connecting! I'm very interested in [Company], especially the work your [team/area] team does. Would you have 15 minutes for a quick chat sometime soon? I'd love to hear what it's like to work there and what the team values most.

Totally understand if your schedule is busy.
Best regards,
[Your Name]"""),
]
