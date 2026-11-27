package main

import (
	"encoding/csv"
	"encoding/json"
	"log"
	"net/http"
	"sort"
	"strconv"
)

// Order is one customer order and its total in cents.
type Order struct {
	ID    string `json:"id"`
	Total int    `json:"total"`
}

var orders = map[string]Order{
	"o-1": {ID: "o-1", Total: 1200},
	"o-2": {ID: "o-2", Total: 450},
}

func sortedOrders() []Order {
	list := make([]Order, 0, len(orders))
	for _, o := range orders {
		list = append(list, o)
	}
	sort.Slice(list, func(i, j int) bool { return list[i].ID < list[j].ID })
	return list
}

func listOrders(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	_ = json.NewEncoder(w).Encode(sortedOrders())
}

func exportOrders(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "text/csv")
	out := csv.NewWriter(w)
	_ = out.Write([]string{"id", "total"})
	for _, o := range sortedOrders() {
		_ = out.Write([]string{o.ID, strconv.Itoa(o.Total)})
	}
	out.Flush()
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /v1/orders", listOrders)
	mux.HandleFunc("GET /v1/orders/export", exportOrders)
	log.Fatal(http.ListenAndServe(":8080", mux))
}
