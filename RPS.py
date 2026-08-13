def player(prev_play, opponent_history=[]):

    if prev_play == "":
        opponent_history.clear()
        guess = "R"
        return guess
    opponent_history.append(prev_play)

    counter = { "R": "P", "P": "S","S": "R"}
#give a history and state size soo it will predit what opponet will play next
    def predict_from_pattern(history, pattern_length):

        if len(history) <= pattern_length:
            return None

        current_pattern = tuple(history[-pattern_length:])

        counts = {"R": 0,"P": 0,"S": 0 }
        for i in range(len(history) - pattern_length):

            old_pattern = tuple(
                history[i:i + pattern_length]
            )
            if old_pattern == current_pattern:

                next_move = history[i + pattern_length]

                counts[next_move] += 1

        total = sum(counts.values())

        if total == 0:
            return None
#get the value
        prediction = max(counts,key=counts.get)

        confidence = counts[prediction] / total

        return prediction, confidence, total

    predictions = []
#multiple markov orders
    for pattern_length in [1, 2, 3, 4, 5]:

        result = predict_from_pattern(
            opponent_history,
            pattern_length
        )

        if result is not None:

            prediction, confidence, samples = result

            predictions.append((pattern_length,confidence,samples,prediction))

    prediction = None

    if predictions:

        reliable_predictions = [x for x in predictions if x[2] >= 2]

        if reliable_predictions:

            reliable_predictions.sort(key=lambda x: (x[1],x[2],x[0]),reverse=True)
            best = reliable_predictions[0]
            pattern_length = best[0]
            confidence = best[1]
            samples = best[2]
            prediction = best[3]

    if prediction is None:
        counts = {
            "R": opponent_history.count("R"),
            "P": opponent_history.count("P"),
            "S": opponent_history.count("S")
        }

        prediction = max(counts,key=counts.get) 

    guess = counter[prediction]
    return guess