"""English content: prompts, know-how, encouragement, LinkedIn and networking.
Every prompt is ready to copy. People fill in the parts in square brackets in their AI chat."""

CV = "[Paste your CV here or attach it as a file in the chat]"
AD = "[Paste the job ad here]"
CV_OPTIONAL = "[Paste your CV here or delete this part]"

# ================================================================ CV
# (title, explanation, prompt)

CV_STEPS = [
    ("Step 1. Assessment",
     "Start a new chat and paste this prompt. The AI assesses your CV and tells you what works and what to improve.",
     f"""You are an experienced career consultant helping me improve my CV. Let's go one step at a time.

First, rate my CV on a scale of 0–100 and give me:
- a short overall verdict (1–2 sentences)
- 3–5 strengths
- 3–6 specific areas to improve, for example whether it lists duties instead of results, lacks numbers, uses weak verbs or includes irrelevant information.

Don't rewrite the CV yet. We'll get to that next.

My CV:
{CV}"""),
    ("Step 2. Follow-up questions",
     "Paste this into the same chat. The AI asks about your achievements so they can be rewritten with the XYZ formula. The more detail you give, the stronger your CV becomes, and the AI doesn't have to make anything up. Answer in your own words. Estimates are fine.",
     """Next, ask me 5–8 questions that will help rewrite my achievements using the XYZ formula: "Accomplished [X], as measured by [Y], by doing [Z]".

- Ask about concrete results and numbers: people, money, deadlines and percentages.
- Also ask which tools and methods I used.
- Tie each question to a specific job or bullet point in my CV.
- Add a short example answer to each question.

Wait for my answers before you continue."""),
    ("Step 3. New CV",
     "Once you've answered the questions, paste this into the same chat. The AI rewrites your CV in the Harvard format.",
     """Now rewrite my CV in the Harvard format, using my original CV and my answers.

Structure:
- My name centred at the top, with contact details below it: phone, email, city and LinkedIn.
- Sections in this order: Profile (2–3 sentences), Experience, Education, Volunteering or Leadership (if any) and Skills & Languages.
- Section headings in capital letters with a horizontal line underneath.
- For each role: the organisation in bold and the location on the first line, then the job title in italics with the dates on the right. Below them, 2–5 bullet points.
- For education: the institution, location, degree and dates in the same way.

Content:
- Start every bullet with a strong action verb, such as led, developed or increased.
- Use the XYZ formula whenever the information allows.
- Most recent first in every section. Two pages at most, ideally one.
- No photo, age or marital status.
- Don't invent anything. If a number is missing, phrase the bullet without it.

Write the CV in the same language as the original. Finally, list anything I should double-check or add myself."""),
]

CV_LANG_TIP = "Want your CV in another language? Add this to the end of the prompt, for example: *Write the CV in Finnish.*"

REFINE_INTRO = "If the finished CV still needs work, copy a suitable request into the same chat. You can also edit a request or write your own."

REFINE_EXAMPLES = [
    "Condense the CV to one page.",
    "Highlight my leadership and project management experience more.",
    "Tailor the CV to this job ad: [paste the ad here]",
    "Shorten the profile summary to two sentences.",
    "Translate the CV into Finnish.",
    "Make the wording sharper and cut any repetition.",
    "Check the grammar and make the date formats consistent.",
    "I'm changing careers. Highlight the skills that are useful in [field].",
    "Add keywords recruiters use when searching for people in [field].",
    "Write two versions: a concise one and a more detailed one.",
]

# ================================================================ JOB AD

KEYWORDS = (
    "Keywords",
    "The AI picks out the skills, tools and phrases from the ad that you should highlight in your CV. If you also paste your CV, the AI compares it with the ad.",
    f"""You are a recruiter and career consultant. Go through the job ad below and help me tailor my CV to it.

1. Who are they really looking for? Answer in 1–2 sentences.
2. List the professional skills and mark each one as required or nice to have.
3. List the tools, software and certifications in the same way.
4. List the interpersonal and other transferable skills.
5. Pick out phrases from the ad that I should repeat word for word in my CV. They help the application get through applicant tracking systems (ATS).
6. Give me 3–4 tips on tailoring my CV to this specific role.

If I also paste my CV, compare it with the ad: which keywords are already there, which are missing and where I could honestly add them.

Write the terms exactly as they appear in the ad and the explanations in English.

Job ad:
{AD}

My CV (optional):
{CV_OPTIONAL}""",
)

LETTER_STEPS = [
    ("Step 1. Questions",
     "The AI first asks about your motivation, experience, skills and what you can bring to the company.",
     f"""You are a career consultant helping me write a cover letter for the job ad below. We'll work in two steps.

First, ask me 5–7 questions. Be sure to ask:
- why this particular company and role interest me
- where I have worked before and what I did there
- which of the skills in the ad I have, with examples
- what results I can bring to the company
- 1–2 questions about the specifics of this role.

If I paste my CV, don't ask about things that are already clear from it.
Wait for my answers before you write the letter.

Job ad:
{AD}

My CV (optional):
{CV_OPTIONAL}"""),
    ("Step 2. Cover letter",
     "Once you've answered the questions, paste this into the same chat. The AI writes the letter based on your answers.",
     """Now write a cover letter based on my answers, 220–350 words long.

- Start with a greeting. If the recruiter's name isn't known, use a neutral one.
- Say right at the start which role I'm applying for and why this company in particular interests me.
- Give 2–3 examples of experience that matches the requirements in the ad. Mention results, ideally in numbers.
- Explain the value I'll bring to the company.
- Close by suggesting a conversation and add a signature.

Write in a lively, confident tone, but not stiff or flattering. Use the keywords from the ad naturally. Don't invent anything. If information is missing, leave a placeholder in square brackets.
Write the letter in the same language as the job ad."""),
]

LETTER_LANG_TIP = "The letter is written in the same language as the job ad. For a different language, add this to the end of the prompt, for example: *Write the letter in Finnish.*"

INTERVIEW_STEPS = [
    ("Step 1. Practice interview",
     "The AI asks one question at a time and gives you feedback on each answer.",
     f"""Help me prepare for a job interview for the role below.

1. List 8–10 likely questions: about motivation, experience and professional skills, plus behavioural questions ("Tell me about a time when…").
2. Then let's practise together. Ask one question at a time and wait for my answer. After each answer, briefly tell me what worked, what I could improve and how to structure the answer with the STAR method. Then move on to the next question.

Job ad:
{AD}"""),
    ("Step 2. Your own questions and a thank-you note",
     "Paste this into the same chat after the practice. Your own questions show the employer you're genuinely interested, and a thank-you note leaves a good final impression.",
     """Now suggest five good questions I can ask in the interview. Also write a short thank-you note I can send to the interviewer afterwards."""),
]

# ================================================================ SUPPORT AND ADVICE

SUPPORT_INTRO = "Pick the situation or question that fits you best and copy the prompt into an AI chat. You can add more in your own words there."

_FEEL = """You are a warm, calm and honest career coach. I'm looking for a job, and {situation}.

Reply to me in English, about 100–170 words. Acknowledge my feelings without drama or clichés. If I tell you what I've already achieved, point it out. Finally, suggest 1–3 small steps I can manage today. If it seems that I'm really struggling, gently encourage me to talk to someone close to me or seek professional help.

In my own words:
[Write here if you like. For example, how many applications you've sent.]"""

SUPPORT_GROUPS = [
    ("🫶 Feelings and wellbeing",
     "If things feel really heavy, talk to someone close to you or seek professional help. You're not alone.",
     [
         ("I'm really stressed", _FEEL.format(situation="the job search is stressing me out a lot and I feel tense all the time")),
         ("I got a rejection", _FEEL.format(situation="I just got a rejection. It hurts and makes me doubt myself")),
         ("No energy or motivation", _FEEL.format(situation="right now I have no energy or motivation to keep going")),
         ("I doubt myself", _FEEL.format(situation="I've started doubting myself, and it feels like I'm not good enough for any job")),
         ("Nervous about an interview", _FEEL.format(situation="I have a job interview coming up and I'm really nervous. Please also share a couple of practical ways to manage the nerves")),
     ]),
    ("🧭 Practical advice", "", [
        ("How do I stand out from other applicants?", """You are an experienced career consultant and recruiter. I want to improve my chances of getting noticed in my job search.

Tell me concretely how I can stand out from other applicants:
- in my CV and cover letter
- on LinkedIn
- by networking and contacting companies directly
- in job interviews.

Give 2–3 practical tips for each point. Finally, suggest three things I should start with this week.

Some background about me:
[Tell the AI about your field, your experience and what kind of job you're looking for]"""),
        ("Nobody replies. What should I do?", """You are an experienced career consultant. I've been sending applications, but I'm not hearing back.

1. Tell me how long it's normal to wait for a reply and when I should get in touch myself.
2. Write a short, polite follow-up message I can send to the recruiter by email or on LinkedIn.
3. Suggest what I can do while I wait to keep my search moving.

My situation:
[Which role you applied for, when you sent the application and who you could write to]"""),
        ("I've been searching for a long time without results", """You are an experienced career consultant. I've been looking for work for a long time without getting anywhere. Help me work out what might be going wrong.

First, ask me 5–6 questions: how many applications I've sent, for what kinds of roles, whether I'm getting interview invitations and at what stage things usually stall. Wait for my answers.

Then tell me the most likely reasons and what to change. Make me a clear plan for the next two weeks."""),
        ("How do I use my network?", """You are an experienced career consultant. I want to use my network in my job search, but I don't know where to start.

1. Help me map out who's in my network: former colleagues, classmates, friends, hobby groups and others.
2. Tell me how to approach them so the request doesn't feel pushy.
3. Write two short message templates: one for someone I know well and one for a looser contact.

The field or role I'm looking for:
[Write here]"""),
        ("How do I organise my job search days?", """You are a career coach. I'm looking for work and want a routine that keeps my search going without burning me out.

Make me a weekly plan with time for applications, networking, building my skills and rest. Keep it realistic and tell me how to stay motivated.

My situation:
[For example, how many hours a day you can spend on your job search and what else is in your week]"""),
        ("There's a gap in my CV", """You are an experienced career consultant. There's a gap in my CV and I don't know how to explain it.

1. Tell me how to present the gap in my CV honestly and positively.
2. Write a short, natural answer I can give if I'm asked about it in an interview.
3. Tell me what skills or experiences from that time I could highlight.

Reason for the gap and how long it lasted:
[For example parental leave, sick leave, studies, moving to another country or unemployment]"""),
        ("I want to change careers", """You are an experienced career consultant. I want to change careers and need a plan.

1. First, ask me about my current skills, my experience and what interests me about the new field. Wait for my answers.
2. Then tell me which of my skills will be useful in the new field and what I should still learn.
3. Make me a 3–6 month plan to get started.

My current field and the field I want to move into:
[Write here]"""),
        ("How do I negotiate my salary?", """You are an experienced career consultant. I need help with salary negotiation.

1. Tell me how to find out a realistic salary level for the role and where to look for information.
2. Advise me on how to answer when I'm asked about salary expectations in an application or interview.
3. Write an example answer that justifies my salary expectation.
4. Tell me what else besides salary I can negotiate.

The role, location and my experience:
[Write here]"""),
        ("Should I accept the offer?", """You are an experienced career consultant. I've received a job offer and I'm wondering whether to accept it. Help me make the decision calmly.

1. First, ask me what matters most to me in a job. Wait for my answer.
2. Then help me compare the offer, or offers, against what matters to me.
3. Tell me what I should still ask the employer before deciding.

Details of the offer:
[Role, salary, contract type, work arrangement and anything else important. If you have two offers, describe both.]"""),
    ]),
]

# ================================================================ HARVARD FORMAT

HARVARD_POINTS = """
- **The right length.** One or two pages is enough. Recruiters skim a CV quickly at first, and the essentials are easy to find.
- **Clear and easy to read.** The structure is simple, and every bullet briefly shows what you achieved.
- **Applicant tracking systems can read it.** A simple structure without tables or columns gets through ATS software.
- **Familiar and professional.** The format is widely known and works for both Finnish and international employers.
"""
HARVARD_INTRO = "The Harvard format is a clean, simple CV template recommended by Harvard University's career services. It works in almost any field."
HARVARD_CAPTION = "Example of a Harvard-format CV. The person and details are fictional."

# ================================================================ KNOW-HOW

THEORY = [
    ("The XYZ formula: how to write about your achievements", """
The formula was popularised by Laszlo Bock, Google's former head of people operations: **"Accomplished [X], as measured by [Y], by doing [Z]"**. X is the result, Y the measure and Z what you did.

> ❌ Responsible for the company's social media.
> ✅ Grew Instagram reach by 40% in six months by launching weekly content series and collaborations with micro-influencers.

> ❌ Worked with customers.
> ✅ Cut customer waiting time from 24 to 4 hours by introducing reply templates and a ticket queue in Zendesk.

**Where to find numbers:** money (saved, earned), time (faster, ahead of schedule), volume (customers, orders, team size), quality (fewer errors, better ratings) and rankings (best out of N).

An estimate is better than no number at all, as long as it's honest. In an interview you may be asked what the number is based on.
"""),
    ("The Harvard CV format", """
The Harvard format is a clean, concise CV template recommended by Harvard's career services to students and recent graduates. It's popular because a recruiter can find the essentials in seconds.

- **Top:** your name centred, with contact details below: phone, email, city and LinkedIn.
- **Sections:** Profile, Experience, Education, Volunteering or Leadership and Skills & Languages. Headings in capital letters with a horizontal line underneath.
- **Each role:** organisation in bold and location on one line, job title in italics and dates on the next, followed by 2–5 bullet points.
- **Bullets** start with an action verb, such as *led* or *developed*. Past roles are written in the past tense.
- **Length and layout:** one or two pages, one font at 10–12 pt, no tables, icons or columns. Most recent first.
- **Leave out** your photo, age and marital status. This is US practice. In Finland a photo on a CV is fairly common, but it isn't required.
"""),
    ("Strong action verbs", """
The verb at the start of a bullet shows what your role was. Weak phrases such as *participated in*, *was responsible for* or *assisted with* hide the result.

- **Leadership:** led, launched, organised, coordinated, mentored
- **Results:** increased, reduced, accelerated, saved, exceeded
- **Building:** developed, designed, implemented, automated
- **Analysis:** researched, assessed, identified, forecast
- **Communication:** negotiated, presented, trained, persuaded
"""),
    ("Keywords and applicant tracking systems (ATS)", """
Many companies process applications in an applicant tracking system (ATS). The system looks for the same words as in the job ad, and recruiters often search for candidates by keyword themselves.

- Use the wording of the ad exactly when it's true for you: *project management*, not *ran projects*; *Excel*, not *spreadsheets*.
- Spell out abbreviations at least once, for example *Search Engine Optimisation (SEO)*.
- Keep the layout simple: no tables, columns, text inside images, headers or footers. Save your CV as a .docx or a text-based PDF.
- Use familiar section names: *Experience*, *Education*, *Skills*.
- Don't list keywords just to please the system. In the end a person reads your CV.
"""),
    ("The cover letter", """
A good cover letter answers one question: why you, and why here? It doesn't repeat your CV.

1. **Opening:** which role you're applying for and what interests you about the company, such as its product, mission or recent news.
2. **Evidence:** 2–3 achievements directly linked to the requirements in the ad, ideally in numbers.
3. **Value:** what you'll get done in your first few months.
4. **Closing:** say you're happy to talk, thank the reader and add your contact details.

The right length is 250–400 words, one page at most. Address the reader by name if you can find it. Write a separate letter for every role, because a generic letter is spotted immediately.
"""),
    ("Common CV mistakes", """
- Duties are listed, but results aren't mentioned (*responsible for…*).
- It runs over two pages, or old and irrelevant experience is described in too much detail.
- There are typos or dates in different formats. Read it aloud or ask a friend to read it.
- The email address is unprofessional or the links don't work.
- The same CV goes to every employer. At least adjust the profile summary and the order of bullets.
- Adjectives without evidence: *stress-resistant, sociable*.
- Lies. They come out faster than you'd think.
"""),
    ("Job interviews and the STAR method", """
When you're asked to describe how you handled something ("Tell me about a time when…"), use the STAR structure:

- **S, Situation:** a brief description of the context.
- **T, Task:** what your task was.
- **A, Action:** what you personally did. This is the most important part.
- **R, Result:** how it turned out, ideally in numbers, and what you learned.

Prepare 5–6 stories in advance: a success, a failure, a disagreement, leadership, a difficult task and fast learning. One story often fits several questions.

Prepare your own questions too, for example: "What does success look like in this role after six months?", "What challenges is the team facing right now?" and "What are the next steps in the process?"
"""),
    ("The job search process and follow-ups", """
- Job searching is a funnel: only some of many applications lead to an interview. Consistency matters more than perfection.
- Set weekly goals for things you control, such as *8 applications and 2 messages to contacts*. Don't set an outcome as your goal, such as *get an offer*.
- If you haven't heard back in 7–10 days, you can send the recruiter a short message. Note the date in the *Next step* column of your application tracker.
- Network. Many roles are filled through referrals. Reach out to former colleagues and alumni of your school on LinkedIn.
- Send a thank-you note within 24 hours of an interview.
"""),
    ("When rejections come", """
Rejections are part of job searching, even for very strong candidates. Often the reason has nothing to do with you: the role was filled internally, the budget changed or the chosen person had rare experience.

- Separate yourself from the outcome. A rejection is about the fit for this particular role, not about your worth.
- If you got as far as an interview, politely ask for feedback.
- Track the things you control: applications sent, preparation and new contacts.
- Take breaks. Burnout during a job search is real, and rest is part of the plan.
- Talk to someone: a friend, a mentor or even an AI. You'll find support prompts on the Progress tab.
"""),
]

# ================================================================ ENCOURAGEMENT

SUPPORT = [
    "Every application moves you forward, even if you haven't heard back yet.",
    "A rejection is about fit, not about your worth.",
    "You've done more than you realise. Look how many boxes are already coloured in.",
    "A small step today beats a perfect plan for tomorrow.",
    "Rest is part of the plan. It's okay to take a break and come back later.",
    "Strong candidates get rejections too. You're in the game, and that's what matters.",
    "Only compare yourself with who you were yesterday.",
    "Your persistence is already an achievement.",
]


# ================================================================ LINKEDIN AND NETWORKING

PROFILE_GUIDE = """
Recruiters search LinkedIn for candidates by keyword, so your profile works like a CV that's always on display. Go through these points in order.

**1. Profile photo and background image**
- Choose a clear, well-lit photo where your face is easy to see, your expression is friendly and the background is calm. It can be casual as long as it's sharp.
- For the background, use an image related to your field or a simple graphic with your job title and specialism.

**2. Headline**
The headline appears under your name in search results, which makes it the most important line on your profile. *Job seeker* or *Open to work* alone doesn't say what you can do.
- Formula: **role | specialism | value you bring**
- Example: *Risk Management Specialist | Credit Risk & Regulatory Reporting | Making risk understandable for decision-makers*
- Use the words a recruiter would search for to find someone like you.

**3. About**
Write 3–5 short paragraphs. Unlike in a CV, here you write in the first person.
1. Who you are and what field you work in.
2. What you're good at. Weave in your most important keywords naturally.
3. 2–3 achievements in numbers. The XYZ formula works here too.
4. What you're looking for next.
5. An invitation to get in touch, plus your email address.

**4. Experience**
- Use the same results-focused bullets as in your CV.
- Write your job title the way people search for it, for example *Data Analyst* rather than an internal company title.
- Link each job to the company's LinkedIn page so the logo appears on your profile.

**5. Skills**
- Add the skills that keep coming up in ads for the roles you want, and pin the most important ones to the top.
- Ask colleagues to endorse your key skills.

**6. Open to Work**
The setting has two visibility options:
- **Recruiters only:** the discreet option. Other members don't see a frame, and LinkedIn tries to hide the signal from recruiters at your current employer.
- **All LinkedIn members:** a green #OpenToWork frame is added to your profile photo. According to data LinkedIn published in 2020, members using the frame received on average 40% more InMails from recruiters.

Also fill in your target roles, location, workplace type (on-site, hybrid or remote) and start date.

**7. Other details**
- Customise your profile URL to *linkedin.com/in/firstname-lastname* and add it to your CV.
- **Location:** your city or region, since recruiters filter searches by location.
- Languages, certifications and courses.
- **Featured:** a portfolio, article, presentation or project outcome.
- **Second language:** you can create a version of your profile in another language. Many recruiters in Finland work in English, so an English version is often useful. Recommendations, however, appear only in your profile's primary language.
- **Recommendations:** 2–3 recommendations from managers or colleagues make your profile more credible. See the Recommendations tab.
"""

PROFILE_PROMPT = (
    "Prompt: improve your LinkedIn profile",
    "The AI suggests headlines, writes your About section and rewrites your experience to highlight results.",
    f"""You are a LinkedIn expert and career consultant. Help me improve my LinkedIn profile so recruiters can find me. My target role: [write your target role, e.g. risk management specialist].

1. Suggest three headline options using the formula role | specialism | value. Use the search terms a recruiter would use to find someone like me.
2. Write an About section in the first person, 3–5 short paragraphs: who I am, what I'm good at, 2–3 achievements in numbers, what I'm looking for and an invitation to get in touch.
3. Write 3–4 results-focused bullets for each job using the XYZ formula: "Accomplished [X], as measured by [Y], by doing [Z]".
4. List 15 skills I should add and mark the five most important.
5. Give me three ideas for the Featured section.

Don't invent facts or numbers. If information is missing, ask me or leave a placeholder in square brackets. Write the profile texts in the same language as the material below unless I ask otherwise.

My CV or current profile texts:
{CV}""",
)

POSTS_GUIDE = """
Posting and commenting regularly keeps you visible to your network and shows your expertise in practice. One post a week is plenty.

**Seven post ideas**
1. **Say you're looking for work:** what you're good at, what kind of role you want, where, and how others can help. Ask people to share the post.
2. **A project story:** the problem, what you did, the result in numbers and what you learned.
3. **What I learned:** a course, certification or book, and three concrete takeaways.
4. **Your take on industry news:** a short summary and your own reasoned opinion.
5. **A thank-you:** highlight a colleague, mentor or team and what you learned from them.
6. **Your job search journey:** an honest, constructive observation, such as what interviews have taught you.
7. **A tips list from your field:** "Five things I wish I'd known when I started".

**What makes a post work**
- The first two lines decide everything, because they're shown before the *…more* link. Open with an interesting claim, a number or a question.
- Write short paragraphs with a blank line between them.
- End with a question readers can answer in the comments.
- Add 3–5 relevant hashtags, such as #riskmanagement, #data or #jobsearch.
- An image, chart or PDF carousel draws more attention.
- Leave thoughtful comments on other people's posts. It's the easiest way to get noticed even when you're not posting yourself.

**Avoid**
- criticising former employers or hiring processes
- long posts without a clear structure
- confidential information about your workplaces.
"""

POSTS_PROMPT = (
    "Prompt: post ideas and a ready-to-publish post",
    "Fill in the parts in square brackets in your AI chat.",
    """You are a LinkedIn content expert. I work in [your profession or target role] and I'm looking for a new job.

1. Suggest seven post ideas that showcase my expertise and help recruiters find me. For each idea, say what it aims to achieve.
2. Then write a ready-to-publish post on this topic: [the topic or experience you want to write about, or ask the AI to pick the best idea].

The post should be 120–200 words. The first two lines must spark curiosity. Write short paragraphs, end with a question for readers and add 3–5 hashtags.
The tone is expert and authentic, not salesy. Don't invent facts. If you need details, ask me first.""",
)

CONNECT_GUIDE = """
**Key limits:** a connection request note can be at most 200 characters. On a free account you can also add a note to only a few connection requests per month (LinkedIn's help pages mention 3–5). So save them for the people who matter most.

**For everyone else, use a two-step approach:** send the connection request without a note and write your actual message once the request has been accepted. Then there's no length limit.

**A good note**
- says why you're contacting this particular person: a shared field, a post, an event or the company
- is short and personal
- doesn't immediately ask for a job or a referral.

All the templates below fit within 200 characters once you fill in the bracketed parts briefly.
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
     "Hi [First Name], I see we're both [School] alumni. I'd love to connect and hear about your career path."),
]

FOLLOWUP_TEMPLATE = (
    "Message once your request is accepted",
    """Hi [First Name],

Thank you for connecting! I'm a [Your Role] with experience in [area of expertise], and I'm currently looking for my next opportunity in [field].

If there are any current or upcoming openings at [Company] where my background could be a fit, I'd be happy to talk about them. I've attached my CV to this message.

Best regards,
[Your Name]""",
)

RECO_GUIDE = """
A LinkedIn recommendation is a public statement about your skills. Recruiters read it like a reference given in advance.

**Who to ask**
- People who have seen your work up close: a manager, colleague, client, partner or someone you managed.
- Ideally soon after a shared project, while memories are still fresh.

**How to ask**
1. **Ask personally first** by message or face to face. Send the official request on LinkedIn only after they've said yes.
2. **Say what you'd like highlighted:** 2–3 skills or one specific project. That makes the recommendation easy to write and on point.
3. **Offer help:** you can send notes about your projects together.
4. **Offer to write a recommendation for them too.**
5. **Say thank you** once the recommendation is published.

**How to request one on LinkedIn:** open the person's profile and choose *More* and *Request a recommendation*. Say how you know each other and what your position was at the time, and write a personal message. You can request one recommendation per position from the same person.

**Tip:** start by writing a recommendation for someone you've worked well with. Many people like to return the favour.
"""

RECO_TEMPLATE = (
    "Recommendation request",
    """Hi [Name],

I hope you're doing well. Working with you on [project] has stayed with me as a really good experience. I especially appreciated [what you valued, e.g. your approach to problem-solving].

I'm currently updating my LinkedIn profile, and a recommendation from you would mean a lot to me. Would you have time to write a short one? It could mention, for example, [skill 1] and [skill 2], or how [specific result].

I'd be happy to write a recommendation for you as well. Just let me know what you'd like me to highlight. I can also send you notes about our projects together if that helps.

Thank you in advance!
[Your Name]""",
)

REFERRAL_GUIDE = """
A referral means that an employee of a company recommends you for an open role. It's usually done through the company's own system or directly to the recruiter.

**Why it's worth it**
- A referred application stands out. The recruiter hears about you from a trusted person and often looks at your application sooner than usual.
- In Finland people talk about the **hidden job market** (*piilotyöpaikat*): many roles are filled through networks before they're advertised, or without an ad at all.
- Many companies pay employees a referral bonus, so your request can benefit the referrer too.

**Who to ask**
1. Former colleagues and managers who now work at the target company.
2. Friends and acquaintances who work there.
3. Alumni of your school.
4. People working in the same team or role as the job you're applying for.
5. Second-degree connections. Ask a mutual contact to introduce you.

**Where to find them**
- On LinkedIn: open the company page and choose *People*. Filter by school, location or role, and check your own 1st- and 2nd-degree connections first.
- In alumni networks, trade unions and professional associations.
- At industry events, meetups and recruitment fairs.
- In Slack, Discord and other online communities in your field.

**How to ask**
1. **Pick a specific open role** and have the link ready. A vague "could you refer me for something?" is hard to act on.
2. **Get to know them before asking** if you don't know each other well. First ask for a short, 15-minute chat about the company and the team.
3. **Make it easy:** send the link to the ad, your CV and a 2–3 sentence summary of why you're a good fit.
4. **Give them an easy way to say no:** "I completely understand if this doesn't work for you."
5. **Thank them and let them know how it went,** even if you don't get the job.

**When**
Ideally, ask for the referral before you apply yourself. At many companies a referral is only recorded if the employee makes it before the candidate has sent their own application.

**Avoid**
- Don't ask a complete stranger for a referral in your very first message.
- Don't send the same message to dozens of people.
- Don't push if you don't hear back. One polite reminder after a week is enough.
"""

REFERRAL_TEMPLATES = [
    ("To an acquaintance or former colleague",
     """Hi [Name],

I noticed that [Company] is hiring for a [Role]: [link to the job ad]. It looks like a great fit for me because [1–2 sentences about your experience and skills that match the ad].

Would you be willing to refer me for the role? I've attached my CV and a short summary to make it as easy as possible for you.

I completely understand if it's not a good time. Thank you either way!
[Your Name]"""),
    ("To a new contact: start with a chat",
     """Hi [First Name],

Thanks for connecting! I'm very interested in [Company], especially your team's work on [team or area]. Would you have 15 minutes for a quick chat at some point? I'd love to hear what it's like to work there and what your team values most.

I completely understand if your calendar is full.
Best regards,
[Your Name]"""),
]

# ================================================================ XYZ FORMULA (CV tab)

XYZ_TITLE = "What is the XYZ formula?"
XYZ_BODY = """
The XYZ formula helps you describe your achievements so a recruiter can see right away what you accomplished. It was popularised by Laszlo Bock, Google's former head of people operations.

> **Accomplished [X], as measured by [Y], by doing [Z]**

- **X is the result:** what you achieved.
- **Y is the measure:** how the result can be shown, for example in percentages, euros, time or volume.
- **Z is the method:** what you did to get there.

You don't always need an exact number. An honest estimate, such as *about 20%*, is better than no number at all. The AI helps you find the numbers in step 2 below.
"""
XYZ_EXAMPLES_TITLE = "Before and after"
XYZ_EXAMPLES = [
    ("🧑‍💼 Specialist", "Responsible for project management.",
     "Rolled out a new ERP system at three sites two weeks early and 8% under budget by coordinating a 12-person project team."),
    ("🛒 Cashier", "Served customers at the checkout.",
     "Served about 300 customers per shift and kept my till accurate for two years without a single discrepancy."),
    ("🎓 Recent graduate", "Wrote my thesis on customer satisfaction.",
     "Ran a customer survey for a local café for my thesis, collected 120 responses and presented five improvement ideas to the owner, two of which were put into practice."),
]

# ================================================================ APPLICATION & INTERVIEW: INTROS

VAC_INFO = {
    "kw": [
        ("Why?", "Recruiters and applicant tracking systems look for the same words in your application as in the job ad. If they're missing, even a good application can go unnoticed."),
        ("How it works", "The AI goes through the ad and picks out the key skills, tools and phrases."),
        ("What you get", "A list of keywords and tips on where to add them in your CV."),
    ],
    "letter": [
        ("Why?", "A good cover letter explains why you in particular are right for this particular role. Recruiters spot a generic letter immediately."),
        ("How it works", "The AI first asks about your motivation and experience, then writes the letter based on your answers."),
        ("Why questions first?", "The AI only knows what you tell it. Without your answers it writes a generic letter that could belong to anyone. When you first share your motivation, experience and concrete examples, the letter becomes personal and convincing. And the AI doesn't have to invent things you haven't done."),
        ("What you get", "A ready cover letter tailored to this ad, which you can still edit."),
    ],
    "interview": [
        ("Why?", "When you've practised your answers in advance, you feel less nervous and answer more clearly."),
        ("How it works", "The AI asks likely interview questions one at a time and gives you feedback on your answers."),
        ("Why one question at a time?", "In a real interview you don't see the questions in advance. You answer them one by one. Practising the same way gets you used to thinking quickly and structuring your answer clearly. You also get feedback on each answer right away and can improve the next one."),
        ("What you get", "Practice, ready STAR stories, your own questions for the employer and a thank-you note."),
    ],
}

SUPPORT_ASKS_FIRST = {"I've been searching for a long time without results", "I want to change careers", "Should I accept the offer?"}
SUPPORT_ASKS_NOTE = "The AI first asks you a few questions so its advice fits your situation."

# ================================================================ PORTFOLIO

PF_WHO = """
A portfolio isn't just for designers and photographers. It's a collection of work samples that shows a recruiter what you can do and how you work. While your CV **tells** people about your skills, a portfolio **shows** them.

A portfolio is especially useful if you
- are applying for creative, communications, marketing, IT or data roles
- are changing careers and want to prove your new skills in practice
- are a recent graduate without much work experience yet
- have results that are hard to explain in text alone.
"""

PF_TYPES = [
    ("🌐 Your own portfolio website",
     "A personal website where you present your work samples and yourself. The most flexible and professional option.",
     "Good for: creative fields, marketing, communications, freelancers.",
     "Tools: Canva Websites, Google Sites, Notion, Wix, WordPress, Framer."),
    ("📄 PDF portfolio",
     "A concise 5–10 page file you can attach to an application or send by email.",
     "Good for: almost any field, especially when the job ad asks for work samples.",
     "Tools: Canva, Google Slides, PowerPoint, Figma."),
    ("🧩 Your field's own platform",
     "A service that professionals and recruiters in your field already use.",
     "Good for: design (Behance, Dribbble), programming and data (GitHub, Kaggle), writing (Medium, your own blog).",
     "Tip: add a short description to each project, not just images or code."),
    ("💼 LinkedIn Featured section",
     "The quickest way to start: add links, PDFs, images and posts to your profile.",
     "Good for: everyone, including people who don't have any other portfolio yet.",
     "Tip: pick your 3–5 best samples and write a one-sentence description for each."),
]

PF_BY_FIELD = [
    ("Marketing and communications", "campaigns and their results, social media posts, newsletters, writing samples, before-and-after comparisons"),
    ("Design and visual work", "brand identities, user interfaces, processes from sketch to final result, photos and layouts"),
    ("IT and data", "GitHub projects, reports and dashboards, analyses, a description of the problem you solved"),
    ("Sales and customer service", "customer feedback (with permission and anonymised), processes you improved, targets reached in numbers"),
    ("Education, social and health care", "programmes or materials you designed, development projects, training and certificates"),
    ("Students and recent graduates", "your thesis, internship outputs, course projects, group work and volunteering"),
]

PF_STEPS = """
1. **Pick your 3–6 best samples.** Quality matters more than quantity. Choose samples related to the roles you want.
2. **Write a short case description for each.** An image or link alone doesn't show what your part was or what you achieved.
3. **Choose a format.** Start light, for example with LinkedIn's Featured section or a PDF. You can build a website later.
4. **Write a short introduction.** In 2–3 sentences, say who you are, what you do and what kind of work you're looking for.
5. **Add your contact details** and a link to your LinkedIn profile.
6. **Link to your portfolio** from your CV, LinkedIn and email signature.
7. **Update it regularly.** Swap old samples for newer and better ones.
"""

PF_CASE = """
A good case description is short and clearly structured. It follows the same logic as the STAR method:

- **Background:** what was the situation or problem?
- **My role:** what did I do? Be honest if it was group work.
- **Execution:** how did I do it and with which tools?
- **Result:** what did I achieve, ideally in numbers?
- **What I learned:** what would I do differently next time?

Remember confidentiality. Ask for permission before publishing an employer's or client's material, and remove identifying details if needed. You can also describe a project in general terms without naming the company.
"""

PF_MISTAKES = """
- Too many samples without curation. A recruiter only has time to look at a few.
- Images without explaining what your part was.
- Outdated or broken links.
- Confidential information shared without permission.
- A portfolio nobody can find: the link is missing from your CV and LinkedIn.
"""

PF_PROMPTS = [
    ("Step 1. Choose what goes in your portfolio",
     "The AI first asks about your experience, then suggests which work to showcase and in what format.",
     """You are an experienced career consultant. I want to create a portfolio to show my skills in my job search.

1. First, ask me 5–6 questions: what field I work in, what kind of job I'm looking for, what projects or work I've done and what of it I can show. Wait for my answers.
2. Then suggest 3–6 work samples I should include in my portfolio and explain why.
3. Recommend a format (my own website, a PDF, my field's platform or LinkedIn's Featured section) and explain why it suits me.

Don't invent projects I haven't mentioned."""),
    ("Step 2. Write a case description",
     "Paste this into the same chat separately for each work sample you chose.",
     """Write a case description of this work sample for my portfolio, 120–200 words long.

Structure:
- Background: the situation or problem
- My role: what I did
- Execution: how and with which tools
- Result: what I achieved, ideally in numbers
- What I learned

Write clearly and professionally, without exaggeration. Don't invent results or numbers. If information is missing, ask me.

Details of the work sample:
[Describe the project in your own words: what was done, what your part was and what came of it]"""),
    ("Step 3. An introduction for your portfolio",
     "Finally, the AI writes a short introduction to open your portfolio.",
     """Write a short introduction for the start of my portfolio, 2–4 sentences. Say who I am, what I do and what kind of work I'm looking for. The tone is professional but warm. Also suggest two alternative headlines for the portfolio's front page.

Use the information from this chat. If anything is missing, ask me."""),
]

# ================================================================ WHERE TO FIND JOBS

JOBS_PLATFORMS = [
    ("🏛️ Työmarkkinatori", "tyomarkkinatori.fi",
     "The public job market service run by the Finnish government, with ads from every field. It is also where you register as a job seeker and create your job search profile.",
     "Good for everyone. At the very least, create a job search profile so you get job suggestions automatically."),
    ("🔎 Duunitori", "duunitori.fi",
     "One of the most popular job search services in Finland. It gathers ads from many sources into one search.",
     "Create a profile and save a Duunivahti alert so new matching jobs arrive in your inbox."),
    ("💼 LinkedIn Jobs", "linkedin.com/jobs",
     "Especially good for expert, IT and international roles. You can often see who is hiring and whom you know at the company.",
     "Turn on Open to Work and save your searches to get alerts about new jobs."),
    ("📰 Jobly", "jobly.fi",
     "Alma Media's job board. Its ads also appear on the Iltalehti and Kauppalehti websites.",
     "Worth checking alongside Duunitori, as not every ad is on both."),
    ("🏫 Kuntarekry", "kuntarekry.fi",
     "Jobs and substitute positions in municipalities, cities, wellbeing services counties and schools.",
     "Good for social and health care, teaching and early childhood education. Set up a job alert."),
    ("🇫🇮 Valtiolle.fi", "valtiolle.fi",
     "Open positions in central government: ministries, agencies and public institutions.",
     "You often apply directly in the service, so set aside time to fill in the form."),
    ("🌍 Indeed", "fi.indeed.com",
     "An international search engine that collects ads from different websites and company career pages.",
     "You can sometimes find jobs here that are not listed anywhere else."),
    ("🤝 Recruitment agencies", "e.g. Barona, Academic Work, StaffPoint, Adecco",
     "Recruitment and staffing companies find employees for their client companies, including gig and fixed-term work.",
     "Register and leave an open application. Agency work is a route to a permanent job for many people."),
]

JOBS_PROFILES_INTRO = "You do not have to find everything yourself. When you create a profile in these services, they suggest jobs that suit you, and employers can find you even before a job has been advertised."

JOBS_PROFILES = [
    ("🔎 Your Duunitori profile",
     """
1. **Create an account** at duunitori.fi.
2. **Fill in your profile:** your skills, work experience and the kind of work you want. You can also upload your CV.
3. **See the jobs picked for you.** Duunitori shows matching jobs in your profile based on your details.
4. **Turn on email alerts** so new matching jobs come straight to your inbox.

**Tip:** also save a Duunivahti alert with the search terms you use most, such as a job title and a city.
"""),
    ("🏛️ Your Työmarkkinatori job search profile",
     """
The job search profile works like a digital skills profile and an open application in one. Log in to Työmarkkinatori and open the **Oma työpolku** (My career path) section.

1. **Fill in the three sections:** Information and skills, Introduction, and Work experience and education. The more precisely you describe your skills, the better the suggestions.
2. **Check the Recommended jobs tab.** Suggestions start appearing after just a few details.
3. **Publish your profile.** Registered employers and recruitment agencies can then contact you through the service. You get a notification by email, but your address is not shown to them.

**Good to know:** the profile is anonymous unless you add identifying details yourself. If you wish, you can attach your CV or LinkedIn profile. From September 2026, publishing a profile is generally mandatory for job seeker clients of the public employment services. The profile alone does not register you as a job seeker, though; you do that in the Asiointi (e‑services) section.
"""),
    ("🇪🇺 EURES: the same profile for Europe",
     """
EURES is the European Union's job mobility portal, with jobs and job seekers from more than 30 countries.

1. **Export your profile to EURES directly from Työmarkkinatori.** The button is at the bottom of the job search profile page.
2. **Get suggestions** for matching jobs outside Finland too.
3. **Employers in other countries** can find you.

**Tip:** the EURES website also has information about living and working in another EU country. When applying abroad, make an English version of your CV.
"""),
]

JOBS_HIDDEN = """
Many jobs are never advertised. These hidden jobs are often filled through recommendations, networks or open applications. Here is how to reach them:

- **Tell people you are looking for work.** Friends, former colleagues and classmates may know of a job that has not been advertised yet.
- **Make a list of companies** you would like to work for and follow their career pages and LinkedIn pages.
- **Send an open application.** Briefly explain what you can do and how you could help this particular company.
- **Go to recruitment events and job fairs.** Recruiters remember people they have met in person.
- **Keep your profile published** on Työmarkkinatori and LinkedIn so recruiters can find you.
"""

JOBS_ROUTINE = """
- **Set up job alerts** in 2–3 services so you do not have to check everything every day.
- **Use several search terms.** The same job can have many titles, for example customer service agent, customer advisor and customer service coordinator.
- **Apply quickly.** Many ads close as soon as a suitable candidate is found, so do not leave your application to the last day.
- **Log every application** in the spreadsheet on the Application tracker tab.
"""

JOBS_PROMPTS = [
    ("Find the right search terms",
     "The AI suggests job titles and search terms that help you find more ads that suit you.",
     """You are an experienced career consultant who knows the Finnish job market. I am looking for work and want to find every ad that suits me.

1. First ask me 4–5 questions about my education, experience, the kind of work I want and where I want to work. Wait for my answers.
2. Then suggest 10–15 job titles and search terms in English and Finnish that I should use.
3. Tell me which of them work well as job alerts on Duunitori, Työmarkkinatori and LinkedIn.
4. Finally, suggest 2–3 related fields or roles I might not have thought of.

Reply in English."""),
    ("Write the introduction for your job search profile",
     "The AI writes a short introduction for your Työmarkkinatori or Duunitori profile based on your CV.",
     """Write an introduction for my job search profile (for example on Työmarkkinatori or Duunitori). Length 500–800 characters.

- Describe what I can do, what experience I have and what kind of work I am looking for.
- Use the keywords of my field so employers and the service's search can find me.
- Do not mention my name, contact details or company names, so the profile stays anonymous.
- The tone is professional but warm.

Do not invent anything that is not in my CV. If information is missing, ask me.

My CV:
[Paste your CV here]"""),
]
