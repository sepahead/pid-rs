; Every pair of clean states has labels before the error. The received row
; (e,d,w,p,c) must agree with each state outside one allowed faulty group.
(set-logic QF_LIA)
(declare-const e Int)
(declare-const d Int)
(declare-const w Int)
(declare-const p Int)
(declare-const c Int)
(declare-const x Int)
(declare-const y Int)
(declare-const u Int)
(declare-const v Int)
(define-fun clean ((a Int) (b Int)) Bool
  (and (<= 0 a 50) (<= 0 b 10)))
(define-fun small ((a Int) (b Int)) Bool
  (and (clean a b) (<= b 5) (<= (mod a 10) 5)))
(define-fun request ((a Int) (b Int)) Int
  (let ((q (+ (- 50 a) (* 10 b)))) (ite (>= q 100) 100 q)))
(define-fun admits ((a Int) (b Int) (h Int)) Bool
  (let ((q (request a b)))
    (or (and (= w b) (= p q) (= c h))
        (and (= e a) (= p q) (= c h))
        (and (= e a) (= d b) (= w b) (= c h))
        (and (= e a) (= d b) (= w b) (= p q)))))
(assert (and (clean e d) (<= 0 w 10) (<= 0 p 100)))
(assert (and (clean x y) (clean u v)))
; Different commands with a common report
(push 1)
(assert (distinct (request x y) (request u v)))
(push 1)
(assert (<= 0 c 50))
(assert (admits x y (mod (+ x y) 51)))
(assert (admits u v (mod (+ u v) 51)))
(check-sat) ; unsat
(pop 1)
(push 1)
(assert (and (= x 0) (= u 50) (= y 0) (= v 0)))
(assert (and (= c 0) (= p 0) (= e 0) (= d 0) (= w 0)))
(assert (admits x y (mod (+ x y) 50)))
(assert (admits u v (mod (+ u v) 50)))
(check-sat) ; sat
(pop 1)
(pop 1)
; Same command but different labels, impossible for an encoder using q alone
(push 1)
(assert (and (= x 0) (= u 0) (= y 5) (= v 6)))
(assert (= (request x y) (request u v)))
(assert (distinct (mod (+ x y) 51) (mod (+ u v) 51)))
(check-sat) ; sat
(pop 1)
; Without an additional label, can the duplicate-count shortcut give a wrong answer?
(assert (= c 0))
(assert (admits x y 0))
(push 1)
(assert (distinct p (request x y)))
(assert (or (distinct d w) (= (request e d) p)))
(check-sat) ; unsat
(pop 1)
; An attainable case where the shortcut saves a rejection
(push 1)
(assert (and (= e 0) (= d 1) (= w 0) (= p 50)))
(assert (small x y))
(assert (distinct p (request e d)))
(check-sat) ; sat
(pop 1)
; Same short report, possible input in each model with different truths
(assert (and (= e 1) (= d 0) (= w 0) (= p 100)))
(assert (and (= u 1) (= v 6) (admits u v 0) (= (request u v) 100)))
(assert (small x y))
(push 1)
(assert (distinct (request x y) 49))
(check-sat) ; unsat
(pop 1)
(check-sat) ; sat
(exit)
