def adapt_steps(steps, literacy="basic"):
    """
    Adjusts the number and complexity of steps based on literacy level.
    - basic: keep only 4–5 short steps
    - intermediate: keep 8
    - advanced: keep everything
    """

    # Basic → shortest version (for rural low-literacy users)
    if literacy == "basic":
        out = []
        for s in steps:
            s = s.strip()
            if len(s) > 120:     # shorten long lines
                s = s[:117] + "..."
            out.append(s)
            if len(out) >= 5:   # show only 5 steps max
                break
        return out

    # Intermediate → show max 8 steps
    elif literacy == "intermediate":
        return steps[:8]

    # Advanced → show everything
    else:
        return steps
