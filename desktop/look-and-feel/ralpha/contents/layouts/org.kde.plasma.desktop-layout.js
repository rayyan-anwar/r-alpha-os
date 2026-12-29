// R-Alpha OS default Plasma desktop layout.
// Uses standard Plasma widgets; no custom privileged service is installed.

var panel = new Panel;
panel.location = "bottom";
panel.height = 48;
panel.alignment = "center";
panel.addWidget("org.kde.plasma.kickoff");
panel.addWidget("org.kde.plasma.icontasks");
panel.addWidget("org.kde.plasma.systemtray");
panel.addWidget("org.kde.plasma.digitalclock");
panel.addWidget("org.kde.plasma.showdesktop");
