import emoji


input=str(input("Input:")).strip()

output=emoji.emojize(input, language="alias")
print(f"Output: {output}")
