def build_response(jobs):
    if not jobs:
        return "Amma, ippudu mee avasaram ki taggina pani dorakaledu. Kotha panulu vaste cheptanu."

    job = jobs[0]
    return (
        f"Amma, mee kosam manchi pani undi. "
        f"{job['Location']} lo {job['Job_Type']} pani. "
        f"Jabbu jeetham {job['Salary']} rupayalu. "
        f"Idi surakshithamaina pradesam."
    )
