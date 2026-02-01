(define (curry-cook formals body) 
  (begin 
    (if (null? (cdr formals))
      `(lambda ,formals ,body)
      `(lambda (,(car formals)) ,(curry-cook (cdr formals) body))
      )
    )
  )

(define (curry-consume curry args)
  (if (null? args)
    curry
    (curry-consume (curry (car args)) (cdr args))
    )
  )

(define-macro (switch expr options)
  (switch-to-cond (list 'switch expr options)))

(define (switch-to-cond switch-expr)
  (begin 
    (define condition (car (cdr switch-expr)))
    (define outcome (car (cdr (cdr switch-expr))))
    (cons 'cond (map (lambda (option) `((equal? ,condition ,(car option)) ,(car (cdr option)))) outcome))
    )
  )