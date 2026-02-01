(define (over-or-under num1 num2) 
    (if (< num1 num2) (- 0 1)
    (if (= num1 num2) 0 1))
    )

(define (make-adder num) 
    (lambda (other_num) (+ num other_num))
)

(define (composed f g) 
    (lambda (x) (f (g x)))
)

(define (repeat f n) 
    (if (= n 1) 
        f 
        (lambda (x) ((composed f (repeat f (- n 1))) x))
    )
)

(define (max a b)
  (if (> a b)
      a
      b))

(define (min a b)
  (if (> a b)
      b
      a))

(define (gcd a b) 
    (define c (min a b))
    (define d (max a b))
    (if (= 1 c)
        1
        (if (zero? (modulo d c))
            c
            (gcd c (modulo d c))
        )
    )
)
