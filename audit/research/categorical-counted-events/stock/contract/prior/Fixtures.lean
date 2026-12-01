prelude
import WholeModel
set_option maxRecDepth 12000
namespace D1Whole.Fixtures
open D1Whole
def unitRows : Table := [(1, ([ascii "A"], [ascii "B"], [ascii "C"], [ascii "T"]))]
def prefixRows : Table := [(1, ([ascii "A"], [ascii "B"], [ascii "C"], [ascii "T"])), (9, ([ascii "A", ascii "A"], [ascii "B"], [ascii "C"], [ascii "T"])), (10, ([ascii "AA"], [ascii "B"], [ascii "C"], [ascii "T"]))]
def unitInput : Bytes := ascii "{\"definition_revision\":\"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1\",\"rows\":[{\"count\":\"1\",\"source_states\":[[\"A\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]}],\"schema\":\"pid-rs/categorical-sxpid3-count-table/v1\",\"sources\":3,\"units\":\"nats\"}\n"
def prefixInput : Bytes := ascii "{\"definition_revision\":\"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1\",\"rows\":[{\"count\":\"1\",\"source_states\":[[\"A\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]},{\"count\":\"9\",\"source_states\":[[\"A\",\"A\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]},{\"count\":\"10\",\"source_states\":[[\"AA\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]}],\"schema\":\"pid-rs/categorical-sxpid3-count-table/v1\",\"sources\":3,\"units\":\"nats\"}\n"
def reorderedInput : Bytes := ascii "{\"definition_revision\":\"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1\",\"rows\":[{\"count\":\"9\",\"source_states\":[[\"A\",\"A\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]},{\"count\":\"1\",\"source_states\":[[\"A\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]},{\"count\":\"10\",\"source_states\":[[\"AA\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]}],\"schema\":\"pid-rs/categorical-sxpid3-count-table/v1\",\"sources\":3,\"units\":\"nats\"}\n"
def zeroLeadingInput : Bytes := ascii "{\"definition_revision\":\"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1\",\"rows\":[{\"count\":\"01\",\"source_states\":[[\"A\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]}],\"schema\":\"pid-rs/categorical-sxpid3-count-table/v1\",\"sources\":3,\"units\":\"nats\"}\n"
def emptySupport : Bytes := ascii "{\"definition_revision\":\"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1\",\"rows\":[],\"schema\":\"pid-rs/categorical-sxpid3-count-table/v1\",\"sources\":3,\"units\":\"nats\"}\n"
def nineInput : Bytes := ascii "{\"definition_revision\":\"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1\",\"rows\":[{\"count\":\"9\",\"source_states\":[[\"A\"],[\"B\"],[\"C\"]],\"target_state\":[\"T\"]}],\"schema\":\"pid-rs/categorical-sxpid3-count-table/v1\",\"sources\":3,\"units\":\"nats\"}\n"
def nineRows : Table := [(9, ([ascii "A"], [ascii "B"], [ascii "C"], [ascii "T"]))]
end D1Whole.Fixtures
