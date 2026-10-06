def progress_bar(current, total, width=40):
    percent = current / total
    filled = int(width * percent)

    bar = "█" * filled + "-" * (width - filled)

    print(
        f"\r|{bar}| {current}/{total} ({percent:.0%})",
        end="",
        flush=True,
    )


total_tasks = 15

# for completed in range(total_tasks + 1):
#     progress_bar(completed, total_tasks)
#     import time
#     time.sleep(0.4)

print("\nAll tasks complete!")

if __name__ == '__main__':
    progress_bar(15, 66, width=40)