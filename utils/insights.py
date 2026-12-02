def generate_insight(category,
                     actual,
                     budget):

    variance = actual-budget

    if variance > 0:

        return f"""
        Actual exceeds budget by
        {variance:,.0f}

        Review this category.
        """

    elif variance < 0:

        return f"""
        Favorable variance observed.

        Saving:
        {abs(variance):,.0f}
        """

    else:

        return "No variance detected."