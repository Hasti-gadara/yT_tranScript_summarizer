def format_time(seconds):
    """Optional: Convert seconds to MM:SS format for timestamps."""
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    return f"{minutes:02d}:{seconds:02d}"