// Package billing computes what a customer is invoiced.
package billing

// Invoice is one customer invoice, amounts in cents.
type Invoice struct {
	Number   string
	Amount   int
	DaysLate int
}

func lateFee(daysLate int) int {
	if daysLate <= 0 {
		return 0
	}
	fee := 100 * daysLate
	if fee > 3000 {
		fee = 3000
	}
	return fee
}

// InvoiceTotal is what the customer owes for inv, late fee included.
func InvoiceTotal(inv Invoice) int {
	return inv.Amount + lateFee(inv.DaysLate)
}

// Overdue reports whether inv is past its due date.
func Overdue(inv Invoice) bool {
	return inv.DaysLate > 0
}
