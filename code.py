def grade():
  currentGrade = int(input("Enter your current semester grade for your class: "))
  keepAScore = (90 - (currentGrade * 0.8)) / 0.2
  print("\nTo keep an A, you must score at least a " + str(keepAScore) + "% to keep an A for semester.")
  keepBScore = (83 - (currentGrade * 0.8)) / 0.2
  print("\nTo keep a B, you must score at least a " + str(keepBScore) + "% to keep a B for semester.")
  keepCScore = (76 - (currentGrade * 0.8)) / 0.2
  print("\nTo keep a C, you must score at least a " + str(keepCScore) + "% to keep a C for semester.")
  keepDScore = (70 - (currentGrade * 0.8)) / 0.2
  print("\nTo get a passing grade, you must score at least a " + str(keepDScore) + "% to pass the class for the semester.")

grade()
