(define (ascending? s) 
    (if (null? s)
        #t
        (if (null? (cdr s))
            #t
            (if (> (car s) (car (cdr s)))
                #f
                (ascending? (cdr s))
            )
        )
    )
)

(define (my-filter pred s) 
    (if (null? s)
        nil
        (if (pred (car s))
            (append (cons (car s) nil) (my-filter pred (cdr s)))
            (my-filter pred (cdr s))
        )
    )
)

(define (interleave lst1 lst2) 
    (if (null? lst1)
        lst2
        (if (null? lst2)
            lst1
            (append 
                (cons (car lst1) (cons (car lst2) nil)) 
                (interleave (cdr lst1) (cdr lst2))
            )
        )
    )
)

(define (no-repeats s) 
    (if (null? s)
        nil
        (begin
            (define s1 (no-repeats (cdr s)))
            (append (cons (car s) nil) (filter (lambda (x) (not (= x (car s)))) s1))
        )
    )
)
