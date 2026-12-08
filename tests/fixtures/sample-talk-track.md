# Opening [core]

By the end of the next five minutes you will know why one in three new Northwind Notes users disappears before their eighth day, and you will have three changes we can ship this quarter to keep them. This is not a story about marketing spend or pricing. It is a story about the first ten minutes inside the product, and about the moment a new user decides whether this tool understands how they think. I will show you the data, one customer, and the fixes.

# The week-one cliff [core]

Look at the retention curve for accounts created since the redesign. Day one looks healthy: most people who sign up create a first note. Day three still looks fine. Then the curve falls off a cliff between day four and day seven, and week-one retention drops from sixty-two percent to forty-one percent. The users we lose are not casual visitors. They imported files, they invited a colleague, and they still left. That tells us the problem is not interest. Something in the first week breaks the promise we made on the sign-up page. When we split the curve by the first action a user takes, the people who start from a blank page leave at twice the rate of people who start from a template. The blank page is where the cliff begins.

# Why it happens [support]

We interviewed twenty-four people who left in their first week. Three themes came up again and again. First, the empty workspace felt like homework: people did not know what a good first note looked like, so they wrote nothing. Second, our folder model asks people to organise before they have anything to organise, which reverses how most of them actually work. Third, the search box returned nothing useful until they had dozens of notes, so the feature we advertise most felt broken in week one. Research shows attention drops after 10 minutes, so new users skim and give up. Whatever the reason, the pattern is clear in the session recordings: people who do not see a useful result in their first session rarely come back for a second.

# A customer story [support]

Let me introduce Maya, a product manager at a small design agency. She signed up on a Monday because a friend sent her a shared meeting note that looked beautiful. She created an account, saw an empty workspace, and closed the tab. On Wednesday she came back with a real problem: she had to prepare for a client review. She searched for her friend's template, found nothing, and spent twenty minutes building folders she never used. On Friday she moved her notes back to a plain document and never returned. Maya did everything we hoped for. She arrived with intent, she came back twice, and she gave us real work to do. We gave her a blank page, a filing exercise, and an empty search box.

# Three fixes we can ship this quarter [core]

First, replace the blank page with three starter templates chosen from the user's sign-up answer, so the first note is useful in under a minute. Second, let notes live without folders until the user has ten of them, and then suggest a structure based on what they actually wrote. Third, seed search with the starter templates and shared notes, so the first search returns something real. Each change is small, each can ship behind a flag, and each targets one of the three themes from the interviews.

# What we tried that failed [optional]

Last spring we tried a guided tour with seven tooltips. Completion was high, but retention did not move, because the tour explained features instead of helping anyone finish real work. We also tried a welcome email series, which raised opens but not second sessions.

# Close [core]

Week one is where we win or lose these users. Approve the three fixes for this quarter, and we will report the new week-one retention curve at the next review.
