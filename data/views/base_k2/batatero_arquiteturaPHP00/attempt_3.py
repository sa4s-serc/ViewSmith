<ifm|tool_calls>
<ifm|tool_call>execute_bash
<ifm|arg_key>command</ifm|arg_key>
<ifm|arg_value>python3 -c "import plantuml; print(plantuml.__version__)" 2>&1; pip show plantuml 2>/dev/null | head -3</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>