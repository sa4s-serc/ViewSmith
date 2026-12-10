<ifm|tool_calls>
<ifm|tool_call>code_exec
<ifm|arg_key>command</ifm|arg_key>
<ifm|arg_value>python3 -c "import diagrams; print(diagrams.__version__)" 2>&1 | head -5; python3 -c "from diagrams import Diagram, Edge; print('ok')" 2>&1 | head -5</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>