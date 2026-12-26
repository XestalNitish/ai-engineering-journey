raw_tags = ["python", "ai", "rag", "python", "ml", "ai", "agents", "rag", "python"]
unique_tags = set(raw_tags)

tag_counts = {}
for tag in raw_tags:
    if tag in tag_counts:
        tag_counts[tag]+=1
    else:
        tag_counts[tag]=1
max_tags=""
max_count=0
for tag,count in tag_counts.items():
    if count>max_count:
        max_count=count
        max_tags=tag
top_tags=(max_tags,max_count)
print("Unique tags:", unique_tags)
print("Tag counts:", tag_counts)
print("Most frequent tag:", max_tags, "with count:", max_count)
print("Top tags:", top_tags)
