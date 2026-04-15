on run argv
	if (count of argv) < 2 then error "Usage: osascript export_pdf.applescript /absolute/path/to/input.pptx /absolute/path/to/output.pdf"
	set inputPath to item 1 of argv
	set outputPath to item 2 of argv
	
	tell application "Microsoft PowerPoint"
		activate
		set beforeCount to count of presentations
		open POSIX file inputPath
		delay 5
		set afterCount to count of presentations
		if afterCount is 0 then error "No presentation is open in PowerPoint."
		set targetIndex to afterCount
		if afterCount is beforeCount then set targetIndex to 1
		save presentation targetIndex in POSIX file outputPath as save as PDF
		close presentation targetIndex saving no
	end tell
end run
