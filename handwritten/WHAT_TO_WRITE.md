# Handwritten items

Write by hand, use the real date you do it, and take a straight, bright photo of each page.

## 1. Brainstorming sketch — `sketch.jpg`

Done by the group, on paper or a whiteboard. This is the early idea, so it does not match the final design.

- Title: "JD.com orders - first idea", the date, and the names of the people who were there.
- Five boxes:
  - USER: user_id, gender, age_range
  - ORDER: user_id, date and time
  - ORDER LINE: item_id, quantity
  - ITEM: item_id, name, brand, price
  - CATEGORY: level 1 name, level 2 name, level 3 name (all in one box)
- Lines: USER 1 to many ORDER, ORDER 1 to many ORDER LINE, ITEM 1 to many ORDER LINE, CATEGORY 1 to many ITEM.

The design change we explain in the report is CATEGORY: one box became three tables, because the level 2 name depends on the level 2 id, not on the item's own category id.

## 2. Grain worksheet — `grain_worksheet.jpg`

Copy these four lines word for word. The underlined parts are the answers.

1. Fact table grain: One row = <u>one item line in one user's order at one time</u>
2. If I aggregated to [<u>order</u> level], I would lose the ability to answer: <u>which items and categories were bought, and how many units of each</u>
3. My fact table will have approximately <u>1,458,161</u> rows at this grain.
4. One example of a non-additive fact (if any) in my data: <u>unit_price, because adding the prices of two items does not mean anything</u>

At order level the table would have 790,148 rows.

## 3. Contribution statement — `contribution_statement.jpg`

One page for all four members. Each person writes their own line and signs it.

> We declare that the work below was done by each member, and that every member can run and explain it.

| Name | Student ID | What I did | Signature | Date |
|---|---|---|---|---|
| Hadi Abdulla | 242UC243PP | | | |
| Lee Xin Wei | 251UC2517T | | | |
| Teoh Xing Ru | 263UC243Z9 | | | |
| Toh Shi Jun | 252UC254RW | | | |

Write only what each person really did.

## 4. Reflection — typed by each member, 150 to 200 words

1. Which task did you personally lead or contribute most to?
2. What was the hardest design decision your group made? Why was it hard?
3. If you had to re-do one part of this assignment without using generative AI, which part would you change and why?
4. One specific step where generative AI gave an answer your group had to correct, and what was wrong with it.

For question 4, `docs/AI_CORRECTIONS.md` lists real cases.
