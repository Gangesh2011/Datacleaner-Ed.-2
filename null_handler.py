'''
What is the problem... Am I going to pass same name lot of time? NO, do you really think I will??
I have two options
 --> my code is basically of two level.. All dramatic modules and one file combine all those module, so that I can run them.
 --> But, my null handler should work independently, same with other module, what if I only need null handler, does I will import my entire module for that??
 --> Similarly, record_history should be independent to.
 --> Now notice one think.. If I use class record_history.py  
        turn_to_df -- Is a helper function, it will work for record_operation it should not be staticmethod
        record_operation -- It is the main function, it directly depends on arguments given by constructor
        save_to_df -- It should be static method, it takes path, but it should act independent.
        now, constructor will ask for path, I will pass, after this module will not be dependent on main, I can use it independently. 
--> Is it the only solution.
No...
what if I create a module for save_to_df (not a basic single function module)
It can detect whether to create copy, run a operation on a main file, stop a operation if risky and create copy file before running.
warn user, throw error if run_risk_operation is False but user runs risky operation.
in that important module, there will be a small cute little function.
which is important for save_record.py 
'''
