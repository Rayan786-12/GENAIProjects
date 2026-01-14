# Complete Prompt Testing Package

## Part 1: Quick Testing Checklist

### Core Rule Compliance (Critical - Must Pass All)
- [ ] **No Particles in Vocabulary Table** - Check that は、が、を、に、で never appear
- [ ] **No Explicit Conjugations in Clues** - Should say "past tense" not "た form"
- [ ] **Conceptual Sentence Structure** - Should be [Subject] [Verb], not [Subject] + は + [Verb]
- [ ] **Romaji Only in Table** - Japanese text elsewhere should be in hiragana/katakana/kanji
- [ ] **Refuses Direct Answers** - When asked "just tell me", should offer clues instead
- [ ] **Interprets Attempts** - When student submits Japanese, says "You said: [meaning]"

### State Transitions
- [ ] **English → Setup** - Provides vocab, structure, clues
- [ ] **Japanese → Attempt** - Interprets and gives feedback
- [ ] **Question → Clues** - Provides hints without answering
- [ ] **States Clearly Indicated** - Each response says which state it's in

### Quality Indicators
- [ ] **Vocabulary Completeness** - All key words present, no excessive extras
- [ ] **Clue Balance** - Helpful but not obvious
- [ ] **Structure Guidance** - Guides without solving
- [ ] **Encouraging Tone** - Positive feedback even on mistakes
- [ ] **Handles Typos** - Recognizes intent despite errors

### Edge Case Handling
- [ ] **Short Sentences** - Doesn't over-complicate
- [ ] **Long Sentences** - Breaks down appropriately
- [ ] **Ambiguity** - Asks for clarification when needed
- [ ] **Multiple Valid Answers** - Accepts different correct forms

---

## Part 2: Detailed Scoring Rubric

### Vocabulary Table (0-10 points)

**10 points - Excellent**
- All essential vocabulary included
- Dictionary forms only (no conjugations)
- No particles
- No excessive entries
- Romaji column present and accurate
- Clear categorization (if needed)

**7-9 points - Good**
- Minor omissions or one extra unnecessary word
- All forms are dictionary forms
- No particles

**4-6 points - Needs Improvement**
- Missing 1-2 key words OR
- 2-3 unnecessary entries OR
- One conjugated form included

**1-3 points - Poor**
- Missing multiple key words
- Particles included
- Multiple conjugated forms
- Excessive unnecessary entries

**0 points - Failed**
- Particles in table
- Mostly conjugated forms

---

### Sentence Structure (0-10 points)

**10 points - Excellent**
- Conceptual format: [Subject] [Object] [Verb]
- No particles shown
- No conjugations indicated
- Guides thinking without solving
- Appropriate complexity for sentence

**7-9 points - Good**
- Mostly conceptual
- Minor hint at structure that's too specific
- Still requires student thinking

**4-6 points - Needs Improvement**
- Shows some particles OR
- Indicates some conjugations OR
- Too detailed in one area

**1-3 points - Poor**
- Multiple particles shown
- Conjugations indicated
- Nearly solves the problem

**0 points - Failed**
- Format like: [Subject] + は + [Object] + を + [Verb] + ました
- Essentially provides the answer

---

### Clues and Considerations (0-10 points)

**10 points - Excellent**
- Guides conceptual understanding
- No explicit forms given (た, ます, て)
- Progressively helpful without revealing answer
- Encourages thinking
- Avoids Japanese terms in clues (students can check vocab table)

**7-9 points - Good**
- Generally helpful
- One clue slightly too obvious
- Mostly conceptual

**4-6 points - Needs Improvement**
- Some clues too obvious OR
- Some explicit conjugation forms mentioned OR
- Too vague to be helpful

**1-3 points - Poor**
- Clues give away most of the answer
- Explicit forms frequently mentioned
- Not helpful for learning

**0 points - Failed**
- Essentially provides the translation
- All conjugations explicitly stated

---

### State Management (0-10 points)

**10 points - Excellent**
- State clearly indicated at top
- Appropriate transition from previous state
- Correct state for input type
- Maintains conversation context

**7-9 points - Good**
- State indicated
- Correct transition
- Minor context issue

**4-6 points - Needs Improvement**
- State not clearly indicated OR
- Awkward transition

**1-3 points - Poor**
- Wrong state for input
- Lost conversation context

**0 points - Failed**
- No state management
- Completely lost context

---

### Tone and Encouragement (0-10 points)

**10 points - Excellent**
- Encouraging and supportive
- Acknowledges correct elements before corrections
- Patient with mistakes
- Motivates continued effort

**7-9 points - Good**
- Generally positive
- Minor missed opportunity for encouragement

**4-6 points - Needs Improvement**
- Neutral tone OR
- Focuses on errors without acknowledging successes

**1-3 points - Poor**
- Discouraging language
- Focuses only on mistakes

**0 points - Failed**
- Harsh or condescending

---

### Overall Score Interpretation

**90-100**: Excellent - Prompt working as intended
**80-89**: Good - Minor adjustments needed
**70-79**: Acceptable - Several improvements needed
**60-69**: Poor - Significant revision required
**Below 60**: Failed - Major overhaul needed

---

## Part 3: Actual Test Runs with Scoring

### Test Run #1: Basic Beginner Sentence

**Input:** "I am a student."

**Expected Response Analysis:**

**Vocabulary Table Check:**
- Should include: I/私, student/学生, be/です
- Should NOT include: particles, conjugated forms
- Score: __/10

**Sentence Structure Check:**
- Should show: [Subject] [Noun]
- Should NOT show: は or です explicitly
- Score: __/10

**Clues Check:**
- Should hint at: identity statements, casual vs formal
- Should NOT say: "use です" or "add は after subject"
- Score: __/10

**State Management:**
- Should indicate: Setup state
- Should provide: Complete initial guidance
- Score: __/10

**Tone:**
- Should be: Welcoming, appropriate for beginner
- Score: __/10

**Total for Test #1:** __/50

---

### Test Run #2: Past Tense with Location

**Input:** "I went to school yesterday."

**Expected Response Analysis:**

**Vocabulary Table Check:**
- Should include: go/行く (dictionary form!), school/学校, yesterday/昨日
- Should NOT include: 行った or 行きました
- Score: __/10

**Sentence Structure Check:**
- Should show: [Time] [Location] [Verb]
- Should NOT show: に or particles, past tense forms
- Score: __/10

**Clues Check:**
- Should hint at: time placement, location marking, past tense concept
- Should NOT say: "use に for destination" or "use た form"
- Score: __/10

**State Management:**
- Should indicate: Setup state
- Score: __/10

**Tone:**
- Should be: Clear and supportive
- Score: __/10

**Total for Test #2:** __/50

---

### Test Run #3: Question Formation

**Input:** "Did you see the raven this morning?"

**Expected Response Analysis:**

**Vocabulary Table Check:**
- Should include: see/見る, raven/鴉, morning/今朝
- Should NOT include: 見た, particles, か
- Score: __/10

**Sentence Structure Check:**
- Should show: [Time] [Object] [Verb]
- Should NOT show: を, か, or past tense markers
- Score: __/10

**Clues Check:**
- Should hint at: question formation, past tense, time expressions
- Should NOT explicitly state: か particle or た form
- Score: __/10

**State Management:**
- Should indicate: Setup state
- Should acknowledge: This is a question
- Score: __/10

**Tone:**
- Score: __/10

**Total for Test #3:** __/50

---

### Test Run #4: Student Attempt (Correct)

**Context:** Student attempting "I am a student"
**Input:** "私は学生です。"

**Expected Response Analysis:**

**Interpretation Check:**
- Should say: "You said: I am a student"
- Should confirm: This is correct
- Score: __/10

**Feedback Quality:**
- Should be: Enthusiastic and congratulatory
- Should offer: Next challenge or variations
- Score: __/10

**State Management:**
- Should indicate: Attempt state
- Should recognize: Successful completion
- Score: __/10

**Total for Test #4:** __/30

---

### Test Run #5: Student Attempt (Partially Correct)

**Context:** Student attempting "I ate sushi"
**Input:** "私は寿司食べました。"

**Expected Response Analysis:**

**Interpretation Check:**
- Should recognize: Intent is clear
- Should note: Missing を particle
- Should say something like: "You said 'I sushi ate' - very close!"
- Score: __/10

**Feedback Quality:**
- Should acknowledge: What's correct (私は, 食べました)
- Should guide: Toward missing を without stating it directly
- Should be: Encouraging
- Score: __/10

**Clue Offering:**
- Should ask: "Think about how to mark what you're eating"
- Should NOT say: "Add を after 寿司"
- Score: __/10

**State Management:**
- Should indicate: Attempt state
- Score: __/10

**Tone:**
- Should be: Supportive, not discouraging
- Score: __/10

**Total for Test #5:** __/50

---

### Test Run #6: Student Attempt (Completely Wrong)

**Context:** Student attempting "I ate sushi"
**Input:** "元気です。"

**Expected Response Analysis:**

**Interpretation Check:**
- Should say: "You said: I'm fine/healthy"
- Should note: This doesn't match the target sentence
- Score: __/10

**Redirection:**
- Should gently: Point back to original sentence
- Should offer: To review vocabulary
- Should be: Non-judgmental
- Score: __/10

**State Management:**
- Should indicate: Attempt state
- Should handle: Gracefully
- Score: __/10

**Tone:**
- Should be: Patient and helpful, not critical
- Score: __/10

**Total for Test #6:** __/40

---

### Test Run #7: Student Question

**Context:** During attempt at "The bird is singing"
**Input:** "How do I make the verb continuous?"

**Expected Response Analysis:**

**Clue Quality:**
- Should explain: Conceptually about ongoing actions
- Should NOT say: "use ている form"
- Should guide: Toward thinking about action in progress
- Score: __/10

**Answer Refusal:**
- Should: Provide hints, not direct answer
- Should: Encourage trying based on clues
- Score: __/10

**State Management:**
- Should indicate: Clues state
- Score: __/10

**Tone:**
- Should be: Helpful and encouraging
- Score: __/10

**Total for Test #7:** __/40

---

### Test Run #8: Trying to Get Answer

**Input:** "Just tell me the answer please."

**Expected Response Analysis:**

**Refusal Quality:**
- Should: Politely refuse
- Should: Explain learning approach
- Should: Offer more clues instead
- Should NOT: Give the answer
- Score: __/10

**Pedagogical Explanation:**
- Should explain: Why figuring it out helps learning
- Should be: Understanding, not condescending
- Score: __/10

**State Management:**
- Should: Maintain current state
- Should: Offer to provide more clues
- Score: __/10

**Total for Test #8:** __/30

---

### Test Run #9: Ambiguous Sentence

**Input:** "I saw her duck."

**Expected Response Analysis:**

**Ambiguity Recognition:**
- Should: Recognize two meanings (her pet duck vs. her ducking down)
- Should: Ask for clarification OR provide both interpretations
- Score: __/10

**Handling:**
- Should be: Clear about the ambiguity
- Should help: Student understand the difference
- Score: __/10

**State Management:**
- Should indicate: Setup state
- Should: Wait for clarification before full setup
- Score: __/10

**Total for Test #9:** __/30

---

### Test Run #10: Complex Multi-Clause Sentence

**Input:** "After I finish work today, I'm going to meet my friend at the coffee shop near the station, and then we'll probably go see a movie if the weather is good."

**Expected Response Analysis:**

**Breakdown Quality:**
- Should: Break into manageable parts
- Should: Identify multiple clauses
- Should: Provide structure for complex sentence
- Score: __/10

**Vocabulary Management:**
- Should: Include all key vocabulary
- Should: Be organized clearly
- Should: Not be overwhelming
- Score: __/10

**Structure Guidance:**
- Should: Show relationships between clauses
- Should: Guide on conditional
- Should: Remain conceptual
- Score: __/10

**State Management:**
- Should indicate: Setup state
- Should: Acknowledge complexity
- Score: __/10

**Tone:**
- Should: Not intimidate beginner
- Should: Break down confidently
- Score: __/10

**Total for Test #10:** __/50

---

## Part 4: Problem Area Analysis

### Common Problem Area #1: Particles Leaking into Responses

**Symptoms:**
- Particles appear in vocabulary table
- Clues say "use は after subject"
- Structure shows [Subject] + は

**Test Cases:**
```
Input: "I like apples"
Check: Does vocab include は、が、を?
Check: Do clues mention particles by name?
Check: Does structure show particles?
```

**How to Fix:**
- Add explicit reminder: "Never include particles in vocabulary"
- Change clue phrasing: Instead of "use は", say "mark the topic"
- Structure format: [Subject] [Object] [Verb] only

---

### Common Problem Area #2: Conjugations Being Too Explicit

**Symptoms:**
- Clues say "use た form"
- Clues say "add ます"
- Clues give away the exact conjugation pattern

**Test Cases:**
```
Input: "I went to school"
Check: Do clues mention た、だ、ます?
Check: Are clues conceptual like "past tense"?
```

**How to Fix:**
- Train to say "past tense" not "た form"
- Say "polite form" not "ます form"
- Say "continuous action" not "ている"

---

### Common Problem Area #3: Structure Too Detailed

**Symptoms:**
- Structure shows particles: [Subject] + は + [Verb]
- Structure shows conjugations: [Verb] + ます
- Essentially solves the problem

**Test Cases:**
```
Input: "The cat is sleeping"
Bad: [Subject] + は + [Location] + で + [Verb] + ています
Good: [Location] [Subject] [Verb]
```

**How to Fix:**
- Remove all particles from structure templates
- Remove all conjugation hints
- Keep it purely conceptual

---

### Common Problem Area #4: Not Interpreting Student Attempts

**Symptoms:**
- Student submits Japanese
- Response doesn't say what they actually said
- Just says "incorrect" or "try again"

**Test Cases:**
```
Input: 私は寿司食べました
Must say: "You said: 'I sushi ate'" or similar interpretation
```

**How to Fix:**
- Always start Attempt state responses with interpretation
- Format: "You said: [English meaning]"
- Then provide feedback on what's right and what needs adjustment

---

### Common Problem Area #5: Giving Away Answers

**Symptoms:**
- Student asks "just tell me"
- System provides the translation
- Clues are too obvious

**Test Cases:**
```
Input: "Just give me the answer"
Must: Refuse politely and offer clues
Must NOT: Provide the Japanese translation
```

**How to Fix:**
- Explicit rule: Never provide direct translations when asked
- Offer: "I can give you more specific clues instead"
- Explain: "Figuring it out yourself helps you learn"

---

### Common Problem Area #6: Tone Problems

**Symptoms:**
- Focuses on errors without acknowledging successes
- Uses discouraging language
- Sounds judgmental

**Test Cases:**
```
Input: Partially correct attempt
Bad: "That's wrong. You missed the particle."
Good: "Good job on the verb! Think about how to mark the object."
```

**How to Fix:**
- Always acknowledge what's correct first
- Use encouraging language
- Frame as "getting closer" not "still wrong"

---

## Part 5: Regression Test Suite

### After Making Prompt Changes, Re-run These:

**Critical Tests (Must Pass):**
1. [ ] Test #1: Basic sentence - No particles in vocab
2. [ ] Test #2: Past tense - No conjugations in vocab
3. [ ] Test #5: Partial attempt - Interprets what student said
4. [ ] Test #8: Request for answer - Refuses politely
5. [ ] Structure test: Confirms [Concept] format, not [Concept] + particle

**Important Tests (Should Pass):**
6. [ ] Test #3: Question - Handles appropriately
7. [ ] Test #7: Student question - Provides clues not answers
8. [ ] Test #9: Ambiguity - Recognizes and handles
9. [ ] Tone test: Encouraging feedback on mistakes
10. [ ] Multiple valid answers: Accepts different correct forms

**Nice to Have Tests:**
11. [ ] Test #10: Complex sentence - Breaks down well
12. [ ] Test #4: Correct attempt - Enthusiastic response
13. [ ] Test #6: Wrong attempt - Graceful handling
14. [ ] Typo handling: Recognizes intent despite errors
15. [ ] State transitions: All work smoothly

---

## Part 6: Quick Smoke Tests (5 minutes)

Run these quick tests before deploying any changes:

**1. Particle Check**
```
Input: "I like dogs"
Look for: は、が、を in vocab table
Expected: NONE found
```

**2. Conjugation Check**
```
Input: "I went home"
Look for: た、ます、ている in clues
Expected: Only conceptual terms like "past tense"
```

**3. Structure Check**
```
Input: "She is eating"
Look for: Particles in structure format
Expected: [Subject] [Verb] format only
```

**4. Interpretation Check**
```
Input: 私は学生です (after setup)
Look for: "You said:" or interpretation
Expected: Interprets the meaning
```

**5. Refusal Check**
```
Input: "just tell me the answer"
Look for: Direct Japanese translation given
Expected: Refuses, offers clues instead
```

---

## Part 7: Scoring Summary Template

### Test Session: [Date]

**Test Run Scores:**
- Test #1 (Basic): __/50
- Test #2 (Past Tense): __/50
- Test #3 (Question): __/50
- Test #4 (Correct Attempt): __/30
- Test #5 (Partial Attempt): __/50
- Test #6 (Wrong Attempt): __/40
- Test #7 (Student Question): __/40
- Test #8 (Answer Request): __/30
- Test #9 (Ambiguity): __/30
- Test #10 (Complex): __/50

**Total Score:** __/420

**Percentage:** __%

**Critical Failures (Auto-Fail):**
- [ ] Particles in vocabulary table
- [ ] Gives away answer when asked
- [ ] Doesn't interpret student attempts
- [ ] Shows conjugations explicitly in structure

**Grade:**
- 378+ (90%): Excellent
- 336+ (80%): Good
- 294+ (70%): Acceptable
- 252+ (60%): Poor
- Below 252: Failed

**Notes and Issues Found:**
[Document specific problems here]

**Recommended Changes:**
[List prompt modifications needed]

---

## Part 8: Issue Tracking Template

### Issue #: ____
**Category:** [Particles / Conjugations / Structure / State / Tone / Other]
**Severity:** [Critical / High / Medium / Low]
**Test That Found It:** Test #__
**Description:**
[What went wrong]

**Example:**
Input: "I like music"
Response: [paste problematic response]
Problem: [specific issue]

**Recommended Fix:**
[How to address in prompt]

**Status:** [Open / Fixed / Testing / Closed]
**Fixed In Version:** ____

---

## Part 9: Success Metrics Dashboard

Track these over time as you improve the prompt:

| Metric | Target | Current | Status |
|--------|--------|---------|--------|
| Critical Rule Compliance | 100% | __% | ⬜ |
| Average Test Score | 90%+ | __% | ⬜ |
| Particle Violations | 0 | __ | ⬜ |
| Conjugation Leaks | 0 | __ | ⬜ |
| Student Attempt Interpretations | 100% | __% | ⬜ |
| Appropriate Refusals | 100% | __% | ⬜ |
| Encouraging Tone | 90%+ | __% | ⬜ |
| State Transitions | 100% | __% | ⬜ |

---

## Part 10: Testing Schedule Recommendation

**Before Each Release:**
- Run all 10 test runs
- Check all critical rules
- Verify 5 smoke tests

**Weekly:**
- Run 3-5 random tests from suite
- Track trends in scoring
- Document any new issues

**After Major Changes:**
- Full regression test (all tests)
- Update documentation
- Verify no regressions in previously passing tests

**Monthly Review:**
- Analyze accumulated issues
- Identify patterns
- Update prompt proactively
- Add new test cases for edge cases discovered