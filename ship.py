import getpass
def ship_eval():
  questions = {
    "Existing Business Commitments": "On a scale of 1-10, how effectively can you balance existing business commitments with responsibilities in a new partnership?",
    "Financial Responsibility": "On a scale of 1-10, how would you rate your ability to make responsible financial decisions when managing a business?",
    "Commitment": "On a scale of 1-10, how committed are you to pursuing long-term business goals, even when challenges arise?",
    "Communication": "On a scale of 1-10, how effectively do you communicate and handle opinions that differ from yours?",
    "Accountability": "On a scale of 1-10, how well do you take responsibility for your decisions and mistakes?",
    "Trustworthiness": "On a scale of 1-10, how trustworthy would you consider yourself when handling confidential business information?",
    "Shared Vision": "On a scale of 1-10, how clearly can you define your long-term business goals and vision?",
    "Problem-solving": "On a scale of 1-10, how effectively do you approach unexpected business challenges?",
    "Competence": "On a scale of 1-10, how would you rate your ability to fulfil the responsibilities you accept?",
    "Conflict Management": "On a scale of 1-10, how well do you handle disagreements and reach compromises?"
    }
  scores = {}
  print("\nWELCOME TO THE BUSINESS PARTNERSHIP EVALUATOR")
  print("Please rate yourself honestly on each question.")
  print("Your ratings must be between 1 and 10.\n")
  
  for parameter, value in questions.items():
    print("\n" + value)
    while True:
      try:
        rating = int(input("Enter your rating (1-10): "))
        if rating < 1 or rating > 10:
          print("Invalid rating. Please enter a number between 1 and 10")
        else:
          scores[parameter] = rating
          break
      except ValueError:
        print("Please enter a valid whole number: ")

  total = sum(scores.values())
  average = total/len(scores)
  percentage = average * 10

  if percentage >= 80:
    classification = "Great Choice"
  elif percentage >= 60:
    classification = "Safe to Proceed"
  else:
    classification = "Proceed with Caution"

  print("\nAssessment completed.")
  print("Administrator authentication required")

  admin_password = "PASSWORD123"

  if admin_password is None:
    print("Administrator password has not been configured")
  else:
    entered_password = getpass.getpass("Enter administrator password: ")

  if entered_password == admin_password:
    print("\n")

    print("\n========== ASSESSMENT RESULTS ==========")

    for parameter, rating in scores.items():
      print(f"{parameter}: {rating}/10")

    print("----------------------------------------")
    print(f"Total Score: {total}/100")
    print(f"Overall Percentage: {percentage:.2f}%")

    print("----------------------------------------")
    print(f"Classification: {classification}")

    print("========================================")

  else:
    print("\nIncorrect pssword. Access denied")
  print("\nThank you for using the Partnership Evaluator!")

ship_eval()