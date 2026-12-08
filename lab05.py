total_seconds = int(input("Enter Video duration in seconds: "))
minutes = total_seconds // 60

seconds = total_seconds % 60

print(f"Video duration: {minutes} minutes and {seconds} seconds")