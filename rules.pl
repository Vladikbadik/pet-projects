check_word(Target, Guess, Colors) :-
    analyze(Target, Target, Guess, Colors).
analyze(_, [], [], []).


analyze(FullWord, [L|T1], [L|T2], [green|Colors]) :-
    !,                       
    analyze(FullWord, T1, T2, Colors). 

analyze(FullWord, [_|T1], [L|T2], [yellow|Colors]) :-
    member(L, FullWord),      
    !,                        
    analyze(FullWord, T1, T2, Colors).

analyze(FullWord, [_|T1], [_|T2], [gray|Colors]) :-
    analyze(FullWord, T1, T2, Colors).