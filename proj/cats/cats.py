"""Typing test implementation"""

from utils import (
    lower,
    split,
    remove_punctuation,
    lines_from_file,
    count,
    deep_convert_to_tuple,
)
from ucb import main, interact, trace
from datetime import datetime
import random


###########
# Phase 1 #
###########


def pick(paragraphs, select, k):
    """Return the Kth paragraph from PARAGRAPHS for which the SELECT returns True.
    If there are fewer than K such paragraphs, return an empty string.

    Arguments:
        paragraphs: a list of strings representing paragraphs
        select: a function that returns True for paragraphs that meet its criteria
        k: an integer

    >>> ps = ['hi', 'how are you', 'fine']
    >>> s = lambda p: len(p) <= 4
    >>> pick(ps, s, 0)
    'hi'
    >>> pick(ps, s, 1)
    'fine'
    >>> pick(ps, s, 2)
    ''
    """
    # BEGIN PROBLEM 1
    cnt=0
    for p in paragraphs:
        if select(p):
            cnt+=1
        if cnt==k+1:
            return p
    return ''
    # END PROBLEM 1


def about(subject):
    """Return a function that takes in a paragraph and returns whether
    that paragraph contains one of the words in SUBJECT.

    Arguments:
        subject: a list of words related to a subject

    >>> about_dogs = about(['dog', 'dogs', 'pup', 'puppy'])
    >>> pick(['Cute Dog!', 'That is a cat.', 'Nice pup!'], about_dogs, 0)
    'Cute Dog!'
    >>> pick(['Cute Dog!', 'That is a cat.', 'Nice pup.'], about_dogs, 1)
    'Nice pup.'
    """
    assert all([lower(x) == x for x in subject]), "subjects should be lowercase."

    # BEGIN PROBLEM 2
    def ans(s_in):
        s1=remove_punctuation(s_in)
        s2=lower(s1)
        s_list=split(s2)

        for s in s_list:
            for sub in subject:
                if s==sub:
                    return True
        return False
    return ans
    # END PROBLEM 2


def accuracy(typed, source):
    """Return the accuracy (percentage of words typed correctly) of TYPED
    compared to the corresponding words in SOURCE.

    Arguments:
        typed: a string that may contain typos
        source: a model string without errors

    >>> accuracy('Cute Dog!', 'Cute Dog.')
    50.0
    >>> accuracy('A Cute Dog!', 'Cute Dog.')
    0.0
    >>> accuracy('cute Dog.', 'Cute Dog.')
    50.0
    >>> accuracy('Cute Dog. I say!', 'Cute Dog.')
    50.0
    >>> accuracy('Cute', 'Cute Dog.')
    100.0
    >>> accuracy('', 'Cute Dog.')
    0.0
    >>> accuracy('', '')
    100.0
    """
    typed_words = split(typed)
    source_words = split(source)
    # BEGIN PROBLEM 3
    len1,len2=len(typed_words),len(source_words)
    if len1==0 and len2==0:
        return 100.0
    elif len1==0 or len2==0:
        return 0.0
    else:
        cnt=0
        for i in range(min(len1,len2)):
            if typed_words[i]==source_words[i]:
                cnt+=1
        return 100*cnt/len1
    # END PROBLEM 3


def wpm(typed, elapsed):
    """Return the words-per-minute (WPM) of the TYPED string.

    Arguments:
        typed: an entered string
        elapsed: an amount of time in seconds

    >>> wpm('hello friend hello buddy hello', 15)
    24.0
    >>> wpm('0123456789',60)
    2.0
    """
    assert elapsed > 0, "Elapsed time must be positive"
    # BEGIN PROBLEM 4
    return len(typed)/5/elapsed*60.0
    # END PROBLEM 4


################
# Phase 4 (EC) #
################


def memo(f):
    """A general memoization decorator."""
    cache = {}

    def memoized(*args):
        immutable_args = deep_convert_to_tuple(args)  # convert *args into a tuple representation
        if immutable_args not in cache:
            result = f(*immutable_args)
            cache[immutable_args] = result
            return result
        return cache[immutable_args]

    return memoized


def memo_diff(diff_function):
    """A memoization function."""
    cache = {}

    def memoized(typed, source, limit):
        # BEGIN PROBLEM EC
        if (typed,source) not in cache:
            diff_value=diff_function(typed,source,limit)
            cache[(typed,source)]=(diff_value,limit)
            print("DEBUG:"," create (typed,source,diff_value,limit) as ",(typed,source,diff_value,limit))
            return diff_value
        else:
            (saved_diff_value,save_limit)=cache[(typed,source)]
            print("DEBUG:"," look up (typed,source,saved_diff_value,save_limit) as ",(typed,source,saved_diff_value,save_limit))
            if limit<=save_limit:
                return saved_diff_value
            else:
                diff_value=diff_function(typed,source,limit)
                print("DEBUG:"," change (typed,source,diff_value,limit) to ",(typed,source,diff_value,limit))
                cache[(typed,source)]=(diff_value,limit)
                return diff_value
        # END PROBLEM EC

    return memoized


###########
# Phase 2 #
###########

@memo
def autocorrect(typed_word, word_list, diff_function, limit):
    """Returns the element of WORD_LIST that has the smallest difference
    from TYPED_WORD based on DIFF_FUNCTION. If multiple words are tied for the smallest difference,
    return the one that appears closest to the front of WORD_LIST. If the
    difference is greater than LIMIT, return TYPED_WORD instead.

    Arguments:
        typed_word: a string representing a word that may contain typos
        word_list: a list of strings representing source words
        diff_function: a function quantifying the difference between two words
        limit: a number

    >>> ten_diff = lambda w1, w2, limit: 10 # Always returns 10
    >>> autocorrect("hwllo", ["butter", "hello", "potato"], ten_diff, 20)
    'butter'
    >>> first_diff = lambda w1, w2, limit: (1 if w1[0] != w2[0] else 0) # Checks for matching first char
    >>> autocorrect("tosting", ["testing", "asking", "fasting"], first_diff, 10)
    'testing'
    """
    # BEGIN PROBLEM 5
    min,ans=diff_function(typed_word,word_list[0],limit),word_list[0]
    for w in word_list:
        if typed_word==w:
            return w
        diff=diff_function(typed_word,w,limit)
        if diff<min:
            min=diff
            ans=w
    if min>limit:
        return typed_word
    return ans
    # END PROBLEM 5


def furry_fixes(typed, source, limit):
    """A diff function for autocorrect that determines how many letters
    in TYPED need to be substituted to create SOURCE, then adds the difference in
    their lengths and returns the result.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of chars that must change

    >>> big_limit = 10
    >>> furry_fixes("nice", "rice", big_limit)    # Substitute: n -> r
    1
    >>> furry_fixes("range", "rungs", big_limit)  # Substitute: a -> u, e -> s
    2
    >>> furry_fixes("pill", "pillage", big_limit) # Don't substitute anything, length difference of 3.
    3
    >>> furry_fixes("roses", "arose", big_limit)  # Substitute: r -> a, o -> r, s -> o, e -> s, s -> e
    5
    >>> furry_fixes("rose", "hello", big_limit)   # Substitute: r->h, o->e, s->l, e->l, length difference of 1.
    5
    """
    # BEGIN PROBLEM 6
    len1,len2=len(typed),len(source)
    diff=abs(len1-len2)
    len_min=min(len1,len2)
    cnt=0
    is_valid=True

    def diff_part(i):
        nonlocal cnt,is_valid
        if i<len_min and typed[i]!=source[i]:
            cnt+=1
        if cnt+diff>limit:
            is_valid=False
            return
        if i<len_min-1:
            diff_part(i+1)
        return
    
    diff_part(0)
    if not is_valid:
        return limit+1
    return cnt+diff
    # END PROBLEM 6

@memo_diff
def minimum_mewtations(typed, source, limit):
    """A diff function for autocorrect that computes the edit distance from TYPED to SOURCE.
    This function takes in a string TYPED, a string SOURCE, and a number LIMIT.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of edits

    >>> big_limit = 10
    >>> minimum_mewtations("cats", "scat", big_limit)       # cats -> scats -> scat
    2
    >>> minimum_mewtations("purng", "purring", big_limit)   # purng -> purrng -> purring
    2
    >>> minimum_mewtations("ckiteus", "kittens", big_limit) # ckiteus -> kiteus -> kitteus -> kittens
    3
    """
    print("DEBUG:"," I am calling minimum_mewtations(typed,source,limit) as",(typed,source,limit))
    if typed==source:
        return 0
    if abs(len(typed)-len(source))>limit:
        return limit+1
    if len(typed)==0 or len(source)==0:
        return len(source)+len(typed)
    if typed[0]==source[0]:
        return minimum_mewtations(typed[1:],source[1:],limit)
    
    remove=minimum_mewtations(typed[1:],source,limit-1)+1
    add=minimum_mewtations(typed,source[1:],limit-1)+1
    substitute=None
    if typed[0]==source[0]:
        substitute=minimum_mewtations(typed[1:],source[1:],limit)
    else:
        substitute=minimum_mewtations(typed[1:],source[1:],limit-1)+1

    return min(remove,add,substitute)

# Ignore the line below
minimum_mewtations = count(minimum_mewtations)

letter_distance=[[10 for _ in range(26)] for __ in range(26)]
letter_pairs_1 = [
    # --- letters next to each other ---
    ['q', 'w'], ['w', 'e'], ['e', 'r'], ['r', 't'], ['t', 'y'], 
    ['y', 'u'], ['u', 'i'], ['i', 'o'], ['o', 'p'],

    ['q', 'a'], 
    ['w', 'a'], ['w', 's'], 
    ['e', 's'], ['e', 'd'], 
    ['r', 'd'], ['r', 'f'], 
    ['t', 'f'], ['t', 'g'], 
    ['y', 'g'], ['y', 'h'], 
    ['u', 'h'], ['u', 'j'], 
    ['i', 'j'], ['i', 'k'], 
    ['o', 'k'], ['o', 'l'], 
    ['p', 'l'],

    ['a', 's'], ['s', 'd'], ['d', 'f'], ['f', 'g'], 
    ['g', 'h'], ['h', 'j'], ['j', 'k'], ['k', 'l'],

    ['a', 'z'], 
    ['s', 'z'], ['s', 'x'], 
    ['d', 'x'], ['d', 'c'], 
    ['f', 'c'], ['f', 'v'], 
    ['g', 'v'], ['g', 'b'], 
    ['h', 'b'], ['h', 'n'], 
    ['j', 'n'], ['j', 'm'], 
    ['k', 'm'],

    ['z', 'x'], ['x', 'c'], ['c', 'v'], ['v', 'b'], ['b', 'n'], ['n', 'm']
]

for x,y in letter_pairs_1:
    '''print('DEBUG:','ord(x)-ord(\'a\')=',ord(x)-ord('a'))
    print('DEBUG:','ord(y)-ord(\'a\')=',ord(y)-ord('a'))
    print('DEBUG:','len(letter_distance)=',len(letter_distance))
    print('DEBUG:','len(letter_distance[0])=',len(letter_distance[0]))'''

    letter_distance[ord(x)-ord('a')][ord(y)-ord('a')]=0.3
    letter_distance[ord(y)-ord('a')][ord(x)-ord('a')]=0.3

letter_distance[ord('j')-ord('a')][ord('y')-ord('a')]=1
letter_distance[ord('y')-ord('a')][ord('j')-ord('a')]=1
letter_distance[ord('j')-ord('a')][ord('b')-ord('a')]=1
letter_distance[ord('b')-ord('a')][ord('j')-ord('a')]=1
letter_distance[ord('p')-ord('a')][ord('q')-ord('a')]=0.5
letter_distance[ord('q')-ord('a')][ord('p')-ord('a')]=0.5

def is_letter(x):
    return 0<=ord(x)<26

def final_diff(typed, source, limit):
    """A diff function that takes in a string TYPED, a string SOURCE, and a number LIMIT.
    If you implement this function, it will be used."""
    if typed==source:
        return 0
    if abs(len(typed)-len(source))>limit:
        return limit+1
    if len(typed)==0 or len(source)==0:
        return len(source)+len(typed)
    if len(typed)==len(source) and len(typed)>=3:
        num_diff_list=[]
        for i in range(len(typed)-1):
            if typed[i]!=source[i]:
                num_diff_list+=[i]
        if len(num_diff_list)==1:
            return letter_distance[ord(typed[num_diff_list[0]])-ord('a')][ord(source[num_diff_list[0]])-ord('a')] if is_letter(typed[num_diff_list[0]]) and is_letter(source[num_diff_list[0]]) else 1
        if len(num_diff_list)==2:
            if typed[num_diff_list[0]]==source[num_diff_list[1]] and typed[num_diff_list[1]]==source[num_diff_list[0]]:
                return 0.5
    
    remove=minimum_mewtations(typed[1:],source,limit-1)+1
    add=minimum_mewtations(typed,source[1:],limit-1)+1
    substitute=None
    if typed[0]==source[0]:
        substitute=minimum_mewtations(typed[1:],source[1:],limit)
    else:
        remain=letter_distance[ord(typed[0])-ord('a')][ord(source[0])-ord('a')] if is_letter(typed[0]) and is_letter(source[0]) else 1
        substitute=minimum_mewtations(typed[1:],source[1:],limit-1)+remain

    return min(remove,add,substitute)


FINAL_DIFF_LIMIT = 6  # REPLACE THIS WITH YOUR LIMIT


###########
# Phase 3 #
###########


def report_progress(typed, source, user_id, upload):
    """Upload a report of your id and progress so far to the multiplayer server.
    Returns the progress so far.

    Arguments:
        typed: a list of the words typed so far
        source: a list of the words in the typing source
        user_id: a number representing the id of the current user
        upload: a function used to upload progress to the multiplayer server

    >>> print_progress = lambda d: print('ID:', d['id'], 'Progress:', d['progress'])
    >>> # The above function displays progress in the format ID: __, Progress: __
    >>> print_progress({'id': 1, 'progress': 0.6})
    ID: 1 Progress: 0.6
    >>> typed = ['how', 'are', 'you']
    >>> source = ['how', 'are', 'you', 'doing', 'today']
    >>> report_progress(typed, source, 2, print_progress)
    ID: 2 Progress: 0.6
    0.6
    >>> report_progress(['how', 'aree'], source, 3, print_progress)
    ID: 3 Progress: 0.2
    0.2
    """
    # BEGIN PROBLEM 8
    cnt=0
    for i in range(len(typed)):
        if typed[i]==source[i]:
            cnt+=1
        else:
            break
    progress=cnt/len(source)
    upload({
        'id':user_id,
        'progress':progress
        })
    return progress
    # END PROBLEM 8


def time_per_word(words, timestamps_per_player):
    """Return a dictionary {'words': words, 'times': times} where times
    is a list of lists that stores the durations it took each player to type
    each word in words.

    Arguments:
        words: a list of words, in the order they are typed.
        timestamps_per_player: A list of lists of timestamps including the time
                          the player started typing, followed by the time the
                          player finished typing each word.

    >>> p = [[75, 81, 84, 90, 92], [19, 29, 35, 36, 38]]
    >>> result = time_per_word(['collar', 'plush', 'blush', 'repute'], p)
    >>> result['words']
    ['collar', 'plush', 'blush', 'repute']
    >>> result['times']
    [[6, 3, 6, 2], [10, 6, 1, 2]]
    """
    tpp = timestamps_per_player  # A shorter name (for convenience)
    # BEGIN PROBLEM 9
    times=[]
    for player in tpp:
        thistime=[]
        for i in range(len(player)-1):
            thistime+=[player[i+1]-player[i]]
        times+=[thistime]
    # END PROBLEM 9
    return {'words': words, 'times': times}


def fastest_words(words_and_times):
    """Return a list of lists indicating which words each player typed fastests.

    Arguments:
        words_and_times: a dictionary {'words': words, 'times': times} where
        words is a list of the words typed and times is a list of lists of times
        spent by each player typing each word.

    >>> p0 = [5, 1, 3]
    >>> p1 = [4, 1, 6]
    >>> fastest_words({'words': ['Just', 'have', 'fun'], 'times': [p0, p1]})
    [['have', 'fun'], ['Just']]
    >>> p0  # input lists should not be mutated
    [5, 1, 3]
    >>> p1
    [4, 1, 6]
    """
    check_words_and_times(words_and_times)  # verify that the input is properly formed
    words, times = words_and_times['words'], words_and_times['times']
    player_indices = range(len(times))  # contains an *index* for each player
    word_indices = range(len(words))    # contains an *index* for each word
    # BEGIN PROBLEM 10
    fast_player=[]
    for i in word_indices:
        ans_i=0
        min_time=times[0][i]
        for j in player_indices:
            if times[j][i]<min_time:
                min_time=times[j][i]
                ans_i=j
        fast_player+=[ans_i]
    
    ans=[]
    for j in player_indices:
        ans_player_j=[]
        for i in word_indices:
            if fast_player[i]==j:
                ans_player_j+=[words[i]]
        ans+=[ans_player_j]
    return ans

    # END PROBLEM 10


def check_words_and_times(words_and_times):
    """Check that words_and_times is a {'words': words, 'times': times} dictionary
    in which each element of times is a list of numbers the same length as words.
    """
    assert 'words' in words_and_times and 'times' in words_and_times and len(words_and_times) == 2
    words, times = words_and_times['words'], words_and_times['times']
    assert all([type(w) == str for w in words]), "words should be a list of strings"
    assert all([type(t) == list for t in times]), "times should be a list of lists"
    assert all([isinstance(i, (int, float)) for t in times for i in t]), "times lists should contain numbers"
    assert all([len(t) == len(words) for t in times]), "There should be one word per time."


def get_time(times, player_num, word_index):
    """Return the time it took player_num to type the word at word_index,
    given a list of lists of times returned by time_per_word."""
    num_players = len(times)
    num_words = len(times[0])
    assert word_index < len(times[0]), f"word_index {word_index} outside of 0 to {num_words-1}"
    assert player_num < len(times), f"player_num {player_num} outside of 0 to {num_players-1}"
    return times[player_num][word_index]


enable_multiplayer = False  # Change to True when you're ready to race.

##########################
# Command Line Interface #
##########################


def run_typing_test(topics):
    """Measure typing speed and accuracy on the command line."""
    paragraphs = lines_from_file("data/sample_paragraphs.txt")
    random.shuffle(paragraphs)
    select = lambda p: True
    if topics:
        select = about(topics)
    i = 0
    while True:
        source = pick(paragraphs, select, i)
        if not source:
            print("No more paragraphs about", topics, "are available.")
            return
        print("Type the following paragraph and then press enter/return.")
        print("If you only type part of it, you will be scored only on that part.\n")
        print(source)
        print()

        start = datetime.now()
        typed = input()
        if not typed:
            print("Goodbye.")
            return
        print()

        elapsed = (datetime.now() - start).total_seconds()
        print("Nice work!")
        print("Words per minute:", wpm(typed, elapsed))
        print("Accuracy:        ", accuracy(typed, source))

        print("\nPress enter/return for the next paragraph or type q to quit.")
        if input().strip() == "q":
            return
        i += 1


@main
def run(*args):
    """Read in the command-line argument and calls corresponding functions."""
    import argparse

    parser = argparse.ArgumentParser(description="Typing Test")
    parser.add_argument("topic", help="Topic word", nargs="*")
    parser.add_argument("-t", help="Run typing test", action="store_true")

    args = parser.parse_args()
    if args.t:
        run_typing_test(args.topic)