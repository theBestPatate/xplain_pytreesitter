# Sooo you decided to use tree-sitter ?

Well tree-sitter was all everyone wanted to talk about a few years ago, especially in the vim/neovim space, and using it to improve movements, text-objects, or colors in Neovim is kind of, *kind of* straightforward if you just want to use what others built. Anyway, if none of that made sense to you it's ok, tree-sitter is just a parsing library that will parse your code into an abstract syntax tree, which is a fancy way of saying it turns your text into a map that the computer actually understands. The killer feature is that you can query this tree using a dead programming language, yeah I'm talking about Scheme, so you can look for all functions, extract all classes, or find only classes that are declared under very specific conditions, and that's the gist of it.

Now, that's pretty cool but the real problem is how do you actually learn to write the queries when the documentation is dogshit because great programmers don't write documentation, right, right? 

# Writing tree-sitter queries : Hell or Skill-issue ?

I'm writing this because I was confused as fuck and I couldn't find any resources to teach me how to use it, and while I could have looked for more experienced people or posted a question on Stackoverflow and risked my mental health, I figured it out the hard way. Which is, after a long time, reading the docs several times, using every llm provider I could use for free, and wasting countless hours of my life on it, I realized that the only way to win is to stop guessing and start automating/guessing the automation.

# My method ?

Now there's probably a better way to do it as I've hinted for a long time in this rant , I meant ,tutorial, but hey, that's the only way I could find. If you want to write queries for python, you'll find that the official pages are basically a bunch of docstrings so short you would think hosting small text files on github wasn't free, but at least the UI is nice and there's even a light mode for the two people in the world who want one. 

The hard way is to look into the codebase and figure it out from the code, which for python is a `grammar.json` file with over 6000 lines, and we're obviously not going to read it, ewww, we're going to use the scripts in this repo to do the dirty work for us.

## The Workflow

The secret is to have a "Rosetta Stone" file where you have every possible python structure, and you use neovim's `:InspectTree` to see what the parser actually thinks is happening, and then you run the test script to see if your query actually captures anything.

1. **Run the generator**: `main.py` will download the latest grammar and spit out a library of queries.
2. **Consult the target**: `query_target.py` contains every weird python edge case I could find.
3. **Run the tests**: `check_queries.py` uses the modern `QueryCursor` API to verify everything.

## The Repo Structure

This repo is managed with `uv`, so you can just run `uv run main.py` and everything should just work without you having to manage a mess of python environments.

```text
.
├── main.py                # The generator (fetches grammar.json)
├── output
│   ├── check_queries.py   # The Test Script
│   ├── node_fields.json   # Raw fields for reference
│   ├── queries.json       # The coerced query library
│   └── query_target.py    # The Rosetta Stone (test file)
├── pyproject.toml
├── README.md
└── uv.lock
```

# 🛑 The "I Lied to Pass the Tests" Section (Ghost Nodes)

I hit 100% on the query syntax tests but that's mainly because I coerced the system into it, and I'll be honest with you, some of these nodes simply do not exist in the way the grammar says they do. You will find that the documentation is a map for a city that was demolished three years ago, so I had to manually fix several queries where the `grammar_name` just doesn't exist in the real AST.

| Original Grammar Name | Modern AST Reality | Why I had to fix it |
| :--- | :--- | :--- |
| **`tuple_expression`** | `(tuple)` | The grammar lists `tuple_expression` but the parser emits a `tuple` node, and using the original name causes an `Invalid node type` error. |
| **`keyword_identifier`** | `(identifier)` | Same type of bs |
| **`lambda_within_for_in_clause`** | `(lambda)` | You see where I'm going with this,right ? |
| **`parenthesized_list_splat`** | `(list_splat)` | The rule seems to be to always simplify right ? |
| **`member_type`** | `(attribute)` | And then bim inconsistency... the parser usually just sees a standard `attribute`. |
| **`union_type`** | `(binary_operator)` | I think depending on your version, `int \| str` is either a `union_type` or just a bitwise OR `binary_operator` occurring inside a type hint. |
| **`comparison_operator` fields** | Positional `(_)` | Don't even get me started on this one ... |

# Conclusion

If you are struggling to make a query work, just remember you're not alone and it's probably someone else's code that is the problem, because there is no way it's you, right, right? Tree-sitter is probably one of the best tools in the open-source space right now and it's a shame there is so little easy-to-access information available about it, but now there is this rant X tutorial and I hope you'll have fun using it. And if you happen to know more about the inner workings of this magical machine, please tell me about it, because I'm willing to write a solid documentation free of charge for the people, and we can finally stop guessing how this magic actually works.
