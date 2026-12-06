import textwrap

def _get_default_header_format(header_type, data : bytes):
    return textwrap.dedent(f"""
        Type: {header_type}
        Size: {len(data)}
    """).encode()
