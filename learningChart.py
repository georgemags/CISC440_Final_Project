# Learning Mode (Part 3, step 4) - chart comparing pre-quiz and post-quiz
#
# Two versions of the same chart, both made from the score() results in learning.py:
#   text_chart() - bars made out of characters that print in the terminal report,
#                  since the game only runs in the terminal
#   save_png()   - a bar chart picture saved next to the JSON file, we use these
#                  for the screenshots, slides and the report
#
# We don't use plt.show() because the window would freeze the game until you close it.
# We make the Figure directly instead of using pyplot, so it doesn't mess with the
# pyplot stuff in campus.py.

PRE_COLOR = "#257de0"   # blue = pre-quiz
POST_COLOR = "#f47230"  # orange = post-quiz (we checked these two are still easy to tell apart for colorblind people)
TEXT_COLOR = "#191919"
MUTED_TEXT = "#666666"
GRID_COLOR = "#e6e6e6"

# SSLP's full name is too long for the chart, so we shorten it (the JSON still has the full name)
SHORT_NAMES = {"Student Sustainability Leadership Program": "SSLP"}


def chart_rows(pre_score, post_score):
    """[(label, pre %, post %), ...] with Overall first, then each topic in quiz order."""
    rows = [("Overall", pre_score["percent"], post_score["percent"])]
    for topic, pre in pre_score["by_topic"].items():
        post = post_score["by_topic"].get(topic, {"correct": 0, "total": 0})
        rows.append((
            SHORT_NAMES.get(topic, topic),
            100 * pre["correct"] / pre["total"] if pre["total"] else 0.0,
            100 * post["correct"] / post["total"] if post["total"] else 0.0,
        ))
    return rows


def text_chart(pre_score, post_score, width=20):
    """Bar chart for the terminal. Only plain ASCII so it doesn't crash on Windows.

    Every line says Pre or Post so you don't have to rely on the = and # to tell them apart.
    """
    lines = [f"Pre vs post score by topic  (each full bar = 100%, '=' pre, '#' post)"]
    for label, pre, post in chart_rows(pre_score, post_score):
        pre_bar = "=" * round(pre / 100 * width)
        post_bar = "#" * round(post / 100 * width)
        lines.append(f"{label:<20} Pre  |{pre_bar:<{width}}| {pre:5.1f}%")
        lines.append(f"{'':<20} Post |{post_bar:<{width}}| {post:5.1f}%")
    return "\n".join(lines)


def save_png(pre_score, post_score, path, player_name=""):
    """Saves a sideways bar chart (pre vs post % for each topic). Returns the path, or None."""
    try:
        from matplotlib.figure import Figure
    except ImportError:
        print("matplotlib is not installed, so the chart image was skipped (the text chart above still shows it).")
        return None

    rows = chart_rows(pre_score, post_score)
    labels = [r[0] for r in rows]
    bar = 0.36    # how thick each bar is
    gap = 0.04    # little space between the pre and post bar of a topic

    fig = Figure(figsize=(8, 0.62 * len(rows) + 1.6), dpi=150)
    ax = fig.add_subplot()

    # sideways bars because the topic names are long
    # we flip the order so Overall ends up at the top
    positions = list(range(len(rows)))[::-1]
    pre_y = [p + (bar + gap) / 2 for p in positions]
    post_y = [p - (bar + gap) / 2 for p in positions]
    ax.barh(pre_y, [r[1] for r in rows], height=bar, color=PRE_COLOR, label="Pre-quiz")
    ax.barh(post_y, [r[2] for r in rows], height=bar, color=POST_COLOR, label="Post-quiz")

    # put the number at the end of each bar so you can read the exact value
    # (and so a 0% bar still shows up as "0%")
    for y, value in list(zip(pre_y, [r[1] for r in rows])) + list(zip(post_y, [r[2] for r in rows])):
        ax.text(value + 1.5, y, f"{value:.0f}%", va="center", fontsize=8, color=MUTED_TEXT)

    ax.set_yticks(positions)
    ax.set_yticklabels(labels, fontsize=9, color=TEXT_COLOR)
    ax.set_xlim(0, 110)   # a bit past 100 so the "100%" labels fit
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=8, color=MUTED_TEXT)
    ax.tick_params(length=0)
    ax.grid(axis="x", color=GRID_COLOR, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "bottom", "left"):
        ax.spines[side].set_visible(False)

    title = "Pre-quiz vs post-quiz score by topic"
    if player_name:
        title += f" ({player_name})"
    ax.set_title(title, loc="left", fontsize=11, color=TEXT_COLOR, pad=26)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False, fontsize=8)
    fig.text(0.01, 0.01, "A score difference only; it does not prove the game caused learning.",
             fontsize=7, color=MUTED_TEXT)

    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(path)
    return path
