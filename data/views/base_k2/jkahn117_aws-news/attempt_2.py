<ifm|tool_calls>
<ifm|tool_call>bash
<ifm|arg_key>command</ifm|arg_key>
<ifm|arg_value>python3 -c "
import diagrams
print(diagrams.__version__)
from diagrams.aws.database import DynamoDB
print('ok')
"</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>