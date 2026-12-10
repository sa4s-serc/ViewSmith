<ifm|tool_calls>
<ifm|tool_call>run
<ifm|arg_key>cmd</ifm|arg_key>
<ifm|arg_value>python3 -c "import diagrams; print(diagrams.__version__)" 2>/dev/null || pip install diagrams -q 2>&1 | tail -1</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>