import jsonlines

def write_jsonl(pairs, output_path):
    with jsonlines.open(output_path, mode='a') as writer:
        for pair in pairs:
            writer.write(pair)