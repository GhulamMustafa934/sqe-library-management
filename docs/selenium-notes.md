# Selenium Notes - Explicit Waits vs. Sleep

## Task 3: Explicit Waits Practice (Flakiness Experiment)

**The Setup:**
For this experiment, a deliberate 1-second artificial delay (`time.sleep(1)`) was added to the backend API's `POST /members/<id>/borrow` endpoint to simulate network latency.

**The Goal:**
To demonstrate why using `time.sleep()` is a bad practice in UI testing and why `WebDriverWait` (Explicit Waits) is required for reliable automation.

### The Experiment:

1. **Using `time.sleep(0.2)`:**
   A test was run where the script clicked the "Borrow" button, paused for only 0.2 seconds using `time.sleep(0.2)`, and then immediately tried to read the updated available copies count from the table.
   
   *Result:* **FAIL (Intermittent)**
   *Reason:* Because the API takes 1 full second to respond, the UI had not yet updated when the script read the screen. The script saw the old value (`2`) instead of the new value (`1`). If we ran this 5 times, it would fail all 5 times because the fixed sleep time is shorter than the network latency.

2. **Using `WebDriverWait` (Explicit Wait):**
   The test was rewritten to use Selenium's `WebDriverWait` combined with `EC.text_to_be_present_in_element`. This tells Selenium to *wait up to 5 seconds* until the text in the specific table cell actually changes to the expected value.
   
   *Result:* **PASS (Reliable)**
   *Reason:* The script intelligently pauses only as long as necessary. As soon as the API responds (after 1 second) and the UI updates, the wait condition is satisfied, and the script proceeds.

### Conclusion:
Fixed delays (`time.sleep()`) make tests slow and flaky. Explicit waits (`WebDriverWait`) make tests fast, deterministic, and reliable by waiting exactly for the condition to be met.