def generate_story(
        revenue_var,
        gp_var,
        np_var,
        highest_expense,
        highest_variance
):

    story = []

    if revenue_var > 0:

        story.append(
            f"""
            Revenue exceeded budget
            by {revenue_var:.2f}%.
            """
        )
        

    else:

        story.append(
            f"""
            Revenue is below target by
            {abs(revenue_var):.2f}%.
            """
        )

    if gp_var > 0:

        story.append(
            f"""
            Gross Profit remains
            above expectations.
            """
        )

    else:

        story.append(
            f"""
            Gross Profit weakened
            against plan.
            """
        )

    if np_var < 0:

        story.append(
            f"""
            Net Profit declined
            primarily due to
            higher operating costs.
            """
        )

    story.append(
        f"""
        Largest Cost Driver:
        {highest_expense}.
        """
    )

    story.append(
        f"""
        Highest Variance:
        {highest_variance}.
        """
    )

    return "\n".join(story)