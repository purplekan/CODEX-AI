import matplotlib.pyplot as plt

# Table data
weeks = [
    "1",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7–9",
    "10–11",
    "12"
]

activities = [
    "Finalize roadmaps & governance\nKick‐off IT training #1\nLaunch remote-work webinar + live Q&A\nWeekly digest #1",
    "Launch Redundancy Support Program\nIT training #2\nWeekly digest #2",
    "Relocation survey sent\nIT training #3\nRedundancy coaching session #1\nWeekly digest #3",
    "Resume workshop #2 & partner outreach\nIT training #4\nShortlist relocation candidates\nWeekly digest #4\n1st Monthly video call",
    "Plan Lyon downsizing\nIT training #5\nConfirm relocation packages\nWeekly digest #5",
    "Final IT migration (legacy read-only)\nContinue Redundancy outreach\nWeekly digest #6",
    "Ongoing support: coaching, workshops, intercultural sessions\nMonitor IT stability & feedback\nWeekly digests #7–9",
    "Wrap up redundancies\nOnboard relocated staff\nExecute Lyon move-out\nPrepare Town Hall\nWeekly digests #10–11",
    "Program evaluation & lessons learned\nQuarterly Town Hall\nFinalize board report"
]

owners = [
    "Alexandre (IT) & Kenneth (Comms)",
    "Neïssa (HR) & Alexandre",
    "Hugo (Ops), Neïssa & Alexandre",
    "Neïssa, Alexandre, Hugo & Kenneth",
    "Neïssa & Hugo",
    "Alexandre & Neïssa",
    "All Leads",
    "Neïssa, Hugo & Kenneth",
    "Kenneth & Board"
]

# Create figure and axis
fig, ax = plt.subplots(figsize=(12, 7))
ax.axis('off')

# Create table
table_data = list(zip(weeks, activities, owners))
col_labels = ["Week", "Activities & Milestones", "Owner(s)"]
table = ax.table(cellText=table_data, colLabels=col_labels, cellLoc='left', loc='center')

# Format table
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 1.8)

# Set title
plt.title("KHAN Secure – Change Management Timetable", fontweight='bold', fontsize=14, pad=20)

# Display
plt.show()
