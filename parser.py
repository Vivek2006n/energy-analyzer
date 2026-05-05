import ast

def parse_code(file_path):
    try:
        with open(file_path, 'r') as file:
            source_code = file.read()
        tree = ast.parse(source_code)
        return tree, source_code
    except Exception as e:
        print(f"Error: {e}")
        return None, None