package billing

import "sort"

const reminderAfterDays = 14

// DueReminders returns the invoices a payment reminder goes out for today, most overdue first.
func DueReminders(invoices []Invoice) []Invoice {
	var due []Invoice
	for _, inv := range invoices {
		if inv.DaysLate >= reminderAfterDays {
			due = append(due, inv)
		}
	}
	sort.Slice(due, func(i, j int) bool { return due[i].DaysLate > due[j].DaysLate })
	return due
}
