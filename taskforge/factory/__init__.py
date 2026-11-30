"""The feature-task factory: new features for a real repository, packaged as Harbor tasks.

Steps: propose a feature (LLM) -> implement it and write tests (LLM) -> check it locally
(fail before, pass after, nothing else breaks, repeatable, mutants caught) -> write the
instruction (LLM, leak-checked) -> package for Harbor -> run Harbor's nop and oracle agents.
"""
