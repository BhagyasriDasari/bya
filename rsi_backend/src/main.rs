use warp::Filter;
use serde::Serialize;

#[derive(Serialize, Clone)]
struct RSI {
    date: String,
    rsi: f64,
}

#[tokio::main]
async fn main() {
    let rsi_data = vec![
        RSI { date: "2025-10-01".into(), rsi: 55.0 },
        RSI { date: "2025-10-02".into(), rsi: 60.2 },
        RSI { date: "2025-10-03".into(), rsi: 48.9 },
    ];

    let rsi_route = warp::path!("rsi")
        .map(move || warp::reply::json(&rsi_data));

    println!("Server running at http://localhost:8000");
    warp::serve(rsi_route).run(([127, 0, 0, 1], 8000)).await;
}
