class Config:
    def __init__(self, args):
        self.input_path = args.input
        self.output_path = args.output
        self.max_pages = args.max_pages
        self.min_words = args.min_words
        self.language = args.language
        self.model = args.model