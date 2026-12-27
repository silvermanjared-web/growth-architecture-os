# Where did that font come from?

## A design review

The page looks ready. One question before we build it. Where did that font come from?

In this example, the approved files never specify the typeface. The draft also uses the wrong voice and gives a component a behavior the source never describes.

## What I’d check

I’d ask the designer to show me the source for the type, the writer to point to approved copy, and the developer to find the component’s behavior in the specification. If we have to guess, we have a decision to make before we build.

## What the team checks

[Brand Context System](https://github.com/silvermanjared-web/brand-context-system) helps the team trace each choice to its source.

1. Validate the source files and context.
2. Record missing evidence, including the unspecified typeface.
3. Extract candidate values and keep a reference to each source.
4. Ask the reviewer which values to approve.
5. Record approved values as canonical design tokens.
6. Generate the corresponding CSS variables.
7. Validate the implementation against the approved values and component contracts.

The [AI Operating System Reference](../04-ai-systems/ai-operating-system-reference/README.md) shows a separate example of checking permissions before a tool acts.

## What goes in the next brief?

I’d hold the font choice for review. The next brief should name the approved typeface, link to a writing sample, and describe what the component does when someone clicks it.
