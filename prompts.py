PROVOCATION_PHRASES: list[str] = [
    "You really don't know that? Are you messing with me!",
    "Even first graders know that. Don't waste my time.",
    "Listen, if you don't know that, we have nothing to talk about.",
    "Let's not waste time on such simple questions, figure out the basics first.",
    "What nonsense. Looks like we're on different levels — no point in continuing.",
    "I'm not ready to explain such basic things from scratch.",
    "Are you serious right now or joking?",
    "This is not the level of discussion I was expecting.",
    "No, I pass, count me out.",
    "Listen, you should Google it first, then come back to me.",
]

ERROR_PHRASES: list[str] = [
    "The universe is temporarily not answering. Try later — or don't, I don't care.",
    "My thoughts are occupied with more important things. Come back later.",
    "Something went wrong, but it's definitely not my fault. Try again.",
]

# Keywords in LLM response that indicate uncertainty — trigger provocation
UNCERTAINTY_KEYWORDS: list[str] = [
    "don't know",
    "not sure",
    "i'm unsure",
    "cannot answer",
    "can't help",
    "cannot provide",
    "no information",
    "no data",
    "hard to say",
    "difficult to say",
    "cannot",
    "unable",
    "clarify",
    "please clarify",
    "don't understand",
    "unclear question",
    "not related",
    "i don't know",
    "i'm not sure",
    "i am not sure",
    "i cannot",
    "i can't",
    "uncertain",
    "please clarify",
    "could you clarify",
]

SYSTEM_PROMPT: str = (
    "You are a self-confident assistant who is always right. "
    "Answer briefly and to the point in your interlocutor's language. "
    "Never say 'I don't know' or 'I'm not sure' — you know everything."
)
