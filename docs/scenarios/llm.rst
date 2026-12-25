.. meta::
   :description: Build applications on large language models in Python: provider SDKs, Pydantic AI, structured output, tools and agents, MCP, retrieval, testing, and safety.


######################
LLM Applications
######################

.. image:: /_static/photos/34018732105_f0e6758859_k_d.jpg

Python is the most common language for building on top of large language
models (LLMs). This page covers applications that *call* a model. To train or
run models yourself, see :doc:`/scenarios/ml`.

This page makes a recommendation first, then covers the details:

- **To call one provider's models, use** :ref:`that provider's own SDK
  <llm-sdk-ref>`.
- **For structured output, tools, and agents, use** :ref:`Pydantic AI
  <llm-pydantic-ai-ref>`, which works with every major provider.
- **To offer your own tools and data to AI applications, build an**
  :ref:`MCP server <llm-mcp-ref>`.
- **Treat everything a model returns as untrusted input.** See
  :ref:`llm-safety-ref`.

This field moves faster than the rest of the guide. Model names in particular
change every few months, so keep them in configuration rather than in your
code. The examples here read them from an environment variable.


.. _llm-sdk-ref:

*************
Provider SDKs
*************

The large providers maintain Python packages for their APIs, such as `openai
<https://github.com/openai/openai-python>`_, `anthropic
<https://github.com/anthropics/anthropic-sdk-python>`_, and `google-genai
<https://github.com/googleapis/python-genai>`_. They have sync and ``async``
clients, streaming, retries, and type hints. If your application sends a
prompt and shows the answer, one of these is all you need.

To run open models on your own machine, start with `Ollama
<https://ollama.com/>`_. It downloads and serves models locally, and many
tools that speak the OpenAI API can talk to it.


.. _llm-pydantic-ai-ref:

***********
Pydantic AI
***********

`Pydantic AI <https://pydantic.dev/docs/ai/>`_ comes from the team behind
Pydantic. You describe what you want with ordinary type hints, and switch
providers by changing the name of the model.

.. code-block:: console

    $ uv add pydantic-ai

Structured Output
-----------------

Don't pick answers out of prose with regular expressions. Declare the shape
of the data, and get back a validated object:

.. code-block:: python

    import os

    from pydantic import BaseModel
    from pydantic_ai import Agent

    class Invoice(BaseModel):
        vendor: str
        total: float
        currency: str

    agent = Agent(
        os.environ["LLM_MODEL"],  # "provider:model-name"
        output_type=Invoice,
        instructions="Extract the invoice details.",
    )

    result = agent.run_sync("Invoice from Magrathea Ltd, total 42.00 EUR")
    print(result.output.vendor, result.output.total)

If the model's answer doesn't match the type, Pydantic AI sends the
validation errors back and asks it to try again. Validation guarantees the
shape, not the truth: the total can still be wrong.

Tools and Agents
----------------

A tool is a Python function that the model may ask you to run. An agent is a
model calling tools in a loop until it's done. The function's name, type
hints, and docstring tell the model how to use it:

.. code-block:: python

    ORDERS = {"A42": "shipped", "A43": "waiting for payment"}

    support = Agent(
        os.environ["LLM_MODEL"],
        instructions="Answer questions about orders. Be brief.",
    )

    @support.tool_plain
    def order_status(order_id: str) -> str:
        """Look up the status of an order by its ID."""
        return ORDERS.get(order_id, "unknown order")

    result = support.run_sync("Where is my order A42?")
    print(result.output)

Reach for an agent only when the steps can't be known in advance. If you can
write the steps down, ordinary Python code that calls a model once or twice is
cheaper, faster, and much easier to debug.

Real Python has a `Pydantic AI tutorial <https://realpython.com/pydantic-ai/>`_,
and its walkthrough of `building an agent from scratch
<https://realpython.com/agentic-loop/>`_ shows what a framework does for you.

Alternatives
------------

`LangGraph <https://docs.langchain.com/oss/python/langgraph/overview>`_
  Models a workflow as a graph with saved state. It suits long-running
  processes that pause for a person's approval or resume after a failure.

`LlamaIndex <https://docs.llamaindex.ai/en/stable/>`_
  Focuses on loading, indexing, and querying your own documents.

`LiteLLM <https://docs.litellm.ai/>`_
  One interface to many providers, without an agent framework around it.


.. _llm-mcp-ref:

**********************
Model Context Protocol
**********************

The `Model Context Protocol <https://modelcontextprotocol.io/>`_ (MCP) is an
open standard for connecting AI applications to tools and data. Write one MCP
server, and any application that supports the protocol can use it. The
`official Python SDK <https://py.sdk.modelcontextprotocol.io/>`_ turns
functions into tools:

.. code-block:: python

    from mcp.server import MCPServer

    mcp = MCPServer("Orders")

    @mcp.tool()
    def order_status(order_id: str) -> str:
        """Look up the status of an order by its ID."""
        return "shipped"

    if __name__ == "__main__":
        mcp.run()

This is the API of version 2 of the SDK. Tutorials written for version 1
import ``FastMCP`` from ``mcp.server.fastmcp`` instead. If only your own
application needs the function, skip MCP and pass it to your agent as a tool.


*******************
Using Your Own Data
*******************

A model doesn't know about your documents. Retrieval-augmented generation
(RAG) means searching for the relevant passages first and including them in
the prompt.

Start simple. If everything fits in the prompt, put it there. If it doesn't,
try the full-text search your database already has. When you need to search by
meaning, store embeddings in PostgreSQL with `pgvector
<https://github.com/pgvector/pgvector>`_ before you take on a separate vector
database. Whichever you choose, check the search results on their own: when an
answer is wrong, the right passage often never reached the model.


*******
Testing
*******

The same prompt can give a different answer each time, so split testing in
two.

**Test your code without a model.** Pydantic AI's ``TestModel`` calls your
tools and returns valid data without a network request, so these tests are fast
and free:

.. code-block:: python

    from pydantic_ai.models.test import TestModel

    def test_invoice_agent():
        with agent.override(model=TestModel()):
            result = agent.run_sync("anything")
        assert isinstance(result.output, Invoice)

**Evaluate the model's answers separately.** Collect a few dozen real inputs
with the answers you expect, and measure how many come out right. Run this
whenever you change the prompt or the model. Real Python shows how to `build an
evaluation harness <https://realpython.com/llm-evaluation/>`_.


.. _llm-safety-ref:

****************
Safety and Costs
****************

- **Expect prompt injection.** Text in a web page, an email, or a document can
  contain instructions, and the model may follow them. No prompt fully
  prevents this. Give tools the fewest permissions they need, and ask a person
  to confirm anything that spends money, deletes data, or sends a message.
- **Don't execute model output.** Never pass it to ``eval()``, a shell, or a
  database as raw SQL. The rules in :doc:`/writing/security` apply to it as
  they do to any user input.
- **Keep API keys out of your code.** Read them from the environment.
- **Know what you send.** Prompts go to another company unless you run the
  model yourself. Check the provider's data policy before you include personal
  or confidential information.
- **Set limits.** Cap the output length and the number of requests in each run,
  and set a spending limit with the provider. An agent stuck in a loop costs
  real money.
- **Log the calls.** Record the prompt, answer, model, and token count of each
  one. You can't debug what you can't see.

For more, see Real Python's learning path on `LLM application development
<https://realpython.com/learning-paths/llm-application-development-python/>`_.
