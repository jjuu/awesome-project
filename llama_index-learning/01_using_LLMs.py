from llama_index.llms.openai import OpenAI




# response = OpenAI().complete("William Shakespeare is ")
# print(response)

# one of the most famous and influential playwrights and poets in history. 
# He was born in Stratford-upon-Avon, England in 1564 and wrote some of the most well-known works in the English language, 
# including plays such as Romeo and Juliet, Hamlet, Macbeth, and Othello. 
# His works are still widely studied and performed today, and he is often considered the greatest writer in the English language.



handle = OpenAI().stream_complete("William Shakespeare is ")

for token in handle:
    print(token.delta, end="", flush=True)

# often regarded as one of the greatest playwrights and poets in the English language. 
# He was born in Stratford-upon-Avon, England in 1564 and wrote numerous plays, sonnets, 
# and poems that have had a lasting impact on literature and culture. 
# Some of his most famous works include "Romeo and Juliet," "Hamlet," "Macbeth," and "A Midsummer Night's Dream." 
# Shakespeare's works are known for their complex characters, intricate plots, and timeless themes that continue to resonate with audiences around the world.
