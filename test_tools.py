from tools import calculator_tool

print(calculator_tool.invoke("125 * 48"))
print(calculator_tool.invoke("250 + 750"))
print(calculator_tool.invoke("144 / 12"))
print(calculator_tool.invoke("sqrt(144)"))
print(calculator_tool.invoke("abc + xyz"))  # invalid input