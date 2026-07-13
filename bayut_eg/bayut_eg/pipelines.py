class ProjectPipeline:

    def process_item(self, item, spider):

        cleaned_item = {}

        for key, value in item.items():

            if isinstance(value, str):
                cleaned_item[key] = value.strip()

            else:
                cleaned_item[key] = value

        return cleaned_item